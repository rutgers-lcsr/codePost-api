# Copyright © 2026 Rutgers, the State University of New Jersey. All rights reserved except as defined by the Rutgers Non-Commercial License, included with this software.
from zoneinfo import ZoneInfo

from rest_framework import serializers
from drf_spectacular.utils import extend_schema_field
from core.serializers.template import ModelSerializerWithPOSTCheck
from core.models import Submission, User
from core.permissions.helpers import feedbackOpenForSubmission, gradesVisibleForSubmission
from core.serializers.file import SubmissionFileSerializer, SubmissionFileWithoutCommentsSerializer, SubmissionFileWithNestedCommentsSerializer
from core.serializers.submissionTest import SubmissionTestSerializer
from core.permissions.helpers import isStudent, isGrader, should_use_student_captions


def formErrorMessage(message, users):
  toRet = message + ": "
  for user in users:
    toRet = toRet + user.email + ", "
  return toRet[:-2]


class SubmissionSerializerWithoutFiles(ModelSerializerWithPOSTCheck):
  dateEdited = serializers.SerializerMethodField()

  students = serializers.SlugRelatedField(many=True, slug_field='email', queryset=User.objects.all(), allow_null=True)

  grader = serializers.SlugRelatedField(many=False, slug_field='email',
                                        queryset=User.objects.all(), required=False, allow_null=True)

  questionResponder = serializers.SlugRelatedField(
      many=False, slug_field='email', queryset=User.objects.all(), required=False, allow_null=True)

  class Meta:
    model = Submission
    fields = ('id', 'assignment', 'students', 'grader', 'isFinalized', 'dateEdited', 'grade', 'queueOrderKey', 'dateUploaded',
              'questionIsOpen', 'questionIsRegrade', 'questionText', 'questionResponder', 'questionResponse', 'questionDate', 'responseDate', 'tests', 'testRunsCompleted', 'lateDayCreditsUsed',)
    read_only_fields = ('dateEdited', 'grade', 'questionText', 'questionDate',
                        'responseDate', 'tests', 'testRunsCompleted')
    POST_permissions_fields = ('assignment',)

  @extend_schema_field(serializers.DateTimeField)
  def get_dateEdited(self, obj):
    tz = ZoneInfo(obj.assignment.course.timezone)
    return obj.dateEdited.astimezone(tz)

  def to_representation(self, obj):
    ret = super().to_representation(obj)
    course = obj.assignment.course

    if 'request' in self.context and should_use_student_captions(self.context['request'].user, course):
        caption_map = course.studentCaptions
        ret['students'] = list(map(lambda x: caption_map[x.email] if x.email in caption_map else x.email, obj.students.all()))
    return ret

class SubmissionSerializer(SubmissionSerializerWithoutFiles):
  # Explicitly use SubmissionFileSerializer for the files relationship
  files = SubmissionFileSerializer(many=True, read_only=True)

  class Meta(SubmissionSerializerWithoutFiles.Meta):
    fields = SubmissionSerializerWithoutFiles.Meta.fields + ('files',)
    read_only_fields = SubmissionSerializerWithoutFiles.Meta.read_only_fields + ('files',)

  def update(self, instance, validated_data):
    if instance.grader and ('grader' in validated_data and validated_data['grader'] is None):
      if self.context['request'].user == instance.grader:
        # The above defines an unclaim condition / operation
        if 'queueOrderKey' not in validated_data:
          if instance.assignment.course.sendReleasedSubmissionsToBack:
            biggestKey = Submission.objects.filter(assignment=instance.assignment).order_by(
                '-queueOrderKey')[0].queueOrderKey + 1
            validated_data['queueOrderKey'] = biggestKey

    changed = self._lateDayCreditsChanged(validated_data)
    instance = super().update(instance, validated_data)
    if changed:
      self._recordLateDayUsage(instance)
    return instance

  @extend_schema_field(serializers.DateTimeField)
  def get_dateEdited(self, obj):
    tz = ZoneInfo(obj.assignment.course.timezone)
    return obj.dateEdited.astimezone(tz)

  def _lateDayCreditsChanged(self, data):
    if self.instance is None:
      return True
    if 'lateDayCreditsUsed' in data and data['lateDayCreditsUsed'] != self.instance.lateDayCreditsUsed:
      return True
    return 'assignment' in data and data['assignment'] != self.instance.assignment

  def _recordLateDayUsage(self, submission):
    course = submission.assignment.course
    if course.lateDayCreditsAllowable is None or submission.lateDayCreditsUsed <= 0:
      return
    try:
      from core.services.audit import record_audit_event
      for student in submission.students.all():
        record_audit_event(
            course=course,
            event_type='late_day_used',
            user=student,
            assignment=submission.assignment,
            meta={'credits_used': submission.lateDayCreditsUsed},
        )
    except Exception:
      pass

  def create(self, validated_data):
    submission = super().create(validated_data)
    self._recordLateDayUsage(submission)
    return submission

  # We can't use validate_students, because we need information from the assignment (the course)
  # Note that we're not checking permissions here, though we could...
  # To consider: validate by request type here
  # Pros: more self-documenting (permissions sit with objects)
  def validate(self, data):
    newData = super().validate(data)
    newFields = self.genProposedFields(newData)

    # This might change if the assignment is changed (of course, the requesting user must have the
    # appropriate permissions for the new course to which they are trying to assign this submission).
    course = newFields['assignment'].course

    # Check that the specified students belong to the submission's course
    badList = []
    for student in newFields['students']:
      if not isStudent(student, course):  # can't add student who is not in the course.
        if not self.instance or (student not in self.instance.students.all()):
          badList.append(student)
    if len(badList) > 0:
      message = formErrorMessage("The following students are not members of the specified course", badList)
      raise serializers.ValidationError(message)

    # Check that the list of students is not empty
    if len(newFields['students']) == 0:
      message = "The students list cannot be empty."
      raise serializers.ValidationError(message)

    # # Check that students are not already tied to other submissions in this course
    badList = []
    # newFields['students'] could be null
    for student in newFields['students']:
      otherSubs = Submission.objects.filter(assignment=newFields['assignment'], students__in=[student])
      if self.instance:
        otherSubs = otherSubs.exclude(pk=self.instance.pk)
      if otherSubs.exists():
        badList.append(student)
    if len(badList) > 0:
      message = formErrorMessage("The following students already have submissions for this assignment", badList)
      raise serializers.ValidationError(message)

    # Check that the specified grader belongs to the relevant course
    if 'grader' in newFields and newFields['grader'] and not isGrader(newFields['grader'], course):
      raise serializers.ValidationError(newFields['grader'].email + " is not a grader of the specified course.")

    # Check that if isFinalized == true, throw an error if grader or grade is null
    if newFields['isFinalized']:
      if newFields.get('grader') is None:
        raise serializers.ValidationError("Finalized submission must have a grader.")

    # Check that at least one student on the submission has enough Late Day Credits left.
    # Only when this write introduces the credits (create, or credits/assignment changed), so
    # unrelated PATCHes are not blocked by a later-lowered allowance.
    if self._lateDayCreditsChanged(newData) and course.lateDayCreditsAllowable is not None and newFields['lateDayCreditsUsed'] is not None and newFields['lateDayCreditsUsed'] > 0:
      atLeastOneStudentHasEnoughLateDayCredits = False
      for student in newFields['students']:
        thisCourseSubmissions = Submission.objects.filter(assignment__course=course, students__in=[student])

        totaLateDayCreditsUsed = 0
        for submission in thisCourseSubmissions:
          if submission.id != newFields['id']:
            totaLateDayCreditsUsed += submission.lateDayCreditsUsed

        if totaLateDayCreditsUsed + newFields['lateDayCreditsUsed'] <= course.lateDayCreditsAllowable:
          atLeastOneStudentHasEnoughLateDayCredits = True

      if not atLeastOneStudentHasEnoughLateDayCredits:
        raise serializers.ValidationError(
            "None of the submission students have enough late day credits remaining for the course.")

    return newData


class AnonymousSubmissionSerializerWithoutFiles(serializers.ModelSerializer):
  grader = serializers.SlugRelatedField(many=False, slug_field='email', queryset=User.objects.all())
  questionResponder = serializers.SlugRelatedField(
      many=False, slug_field='email', queryset=User.objects.all(), required=False, allow_null=True)

  class Meta:
    model = Submission

    fields = ('id', 'assignment', 'grader', 'isFinalized', 'dateEdited', 'grade', 'queueOrderKey', 'dateUploaded', 'questionIsOpen',
              'questionIsRegrade', 'questionText', 'questionResponder', 'questionResponse', 'questionDate', 'responseDate', 'tests', 'testRunsCompleted', 'lateDayCreditsUsed')
    read_only_fields = ('id', 'assignment',
                        'questionText', 'questionDate', 'responseDate', 'tests', 'testRunsCompleted')


class AnonymousSubmissionSerializer(AnonymousSubmissionSerializerWithoutFiles):
  # Explicitly use SubmissionFileSerializer for the files relationship
  files = SubmissionFileSerializer(many=True, read_only=True)

  class Meta(AnonymousSubmissionSerializerWithoutFiles.Meta):
    fields = AnonymousSubmissionSerializerWithoutFiles.Meta.fields + ('files',)
    read_only_fields = AnonymousSubmissionSerializerWithoutFiles.Meta.read_only_fields + ('files',)

# NOTE: SubmissionStatusSerializer and SubmissionStatusUnreleasedSerializer have been removed.
# StudentSubmissionSerializer now handles all student cases:
# - Shows real isFinalized status so students can see their submission
# - Masks grade to None while the feedback axis is closed (or hideGrades)
# - Returns files without comments while the feedback axis is closed

class StudentSubmissionSerializer(serializers.ModelSerializer):
  # Explicitly use SubmissionFileSerializer for the files relationship
  # files = SubmissionFileSerializer(many=True, read_only=True)
  files = serializers.SerializerMethodField()
  students = serializers.SlugRelatedField(many=True, slug_field='email', queryset=User.objects.all())
  questionResponder = serializers.SlugRelatedField(
      many=False, slug_field='email', queryset=User.objects.all(), required=False, allow_null=True)
  hasGrader = serializers.SerializerMethodField()

  @extend_schema_field(serializers.BooleanField)
  def get_hasGrader(self, obj):
    return obj.grader is not None

  class Meta:
    model = Submission
    fields = ('id', 'assignment', 'students', 'isFinalized', 'files', 'grade', 'questionIsOpen', 'questionIsRegrade',
              'questionText', 'questionResponder', 'questionResponse', 'questionDate', 'responseDate', 'dateUploaded', 'hasGrader', 'tests', 'testRunsCompleted', 'lateDayCreditsUsed')
    read_only_fields = ('id', 'assignment', 'students', 'isFinalized', 'files', 'grade', 'questionIsOpen', 'questionIsRegrade',
                        'questionText', 'questionResponder', 'questionResponse', 'questionDate', 'responseDate', 'dateUploaded', 'hasGrader', 'tests', 'testRunsCompleted', 'lateDayCreditsUsed')

  def to_representation(self, obj):
    """Add grader field when studentsCanSeeGraders is enabled"""
    ret = super().to_representation(obj)
    assignment = obj.assignment
    course = assignment.course
    
    # Check if students can see graders:
    # Assignment setting overrides course, otherwise use course default
    if assignment.studentsCanSeeGraders is not None:
      show_grader = assignment.studentsCanSeeGraders
    else:
      show_grader = course.studentsCanSeeGraders
    
    if show_grader and obj.grader:
      ret['grader'] = obj.grader.email
    else:
      ret['grader'] = None
    
    # Grade masking logic — feedback axis open for THIS submission and grades not hidden
    can_view_feedback = gradesVisibleForSubmission(obj)
    if not can_view_feedback:
       ret['grade'] = None

    # Hide draft responses from students — only show when the request is closed
    if obj.questionIsOpen:
      ret['questionResponse'] = ''
      ret['responseDate'] = None

    return ret

  @extend_schema_field(SubmissionFileSerializer(many=True))
  def get_files(self, obj):
    # Comments-bearing files only once the feedback axis is open for this submission
    if feedbackOpenForSubmission(obj):
      return SubmissionFileSerializer(obj.files.all(), many=True).data
    else:
      # Otherwise, return files WITHOUT comments to prevent 403 errors on frontend
      return SubmissionFileWithoutCommentsSerializer(obj.files.all(), many=True).data

class StudentSubmissionSerializerWithoutFiles(StudentSubmissionSerializer):
  # Same grade/grader/response masking as StudentSubmissionSerializer, minus the file contents.
  files = None

  class Meta(StudentSubmissionSerializer.Meta):
    fields = tuple(f for f in StudentSubmissionSerializer.Meta.fields if f != 'files')
    read_only_fields = tuple(f for f in StudentSubmissionSerializer.Meta.read_only_fields if f != 'files')


class StudentSubmissionWithoutGradeSerializer(serializers.ModelSerializer):
  # Explicitly use SubmissionFileSerializer for the files relationship
  files = SubmissionFileSerializer(many=True, read_only=True)
  students = serializers.SlugRelatedField(many=True, slug_field='email', queryset=User.objects.all())
  questionResponder = serializers.SlugRelatedField(
      many=False, slug_field='email', queryset=User.objects.all(), required=False, allow_null=True)

  class Meta:
    model = Submission
    fields = ('id', 'assignment', 'students', 'isFinalized', 'files', 'questionIsOpen', 'questionIsRegrade',
              'questionText', 'questionResponder', 'questionResponse', 'questionDate', 'responseDate', 'dateUploaded', 'tests', 'testRunsCompleted', 'lateDayCreditsUsed')
    read_only_fields = ('id', 'assignment', 'students', 'isFinalized', 'files', 'questionIsOpen', 'questionIsRegrade',
                        'questionText', 'questionResponder', 'questionResponse', 'questionDate', 'responseDate', 'dateUploaded', 'tests', 'testRunsCompleted', 'lateDayCreditsUsed')

class StudentSubmissionFilesOnlySerializer(serializers.ModelSerializer):
  """
  Serializer for student submissions with files only (no comments, no grade, no tests).
  Used when students can view their files but not feedback.
  """
  files = SubmissionFileWithoutCommentsSerializer(many=True, read_only=True)
  students = serializers.SlugRelatedField(many=True, slug_field='email', queryset=User.objects.all())

  class Meta:
    model = Submission
    fields = ('id', 'assignment', 'students', 'isFinalized', 'files', 'dateUploaded')
    read_only_fields = ('id', 'assignment', 'students', 'isFinalized', 'files', 'dateUploaded')

# This is a light-weight serializer to return submission tests
class SubmissionWithTestsSerializer(serializers.ModelSerializer):
  tests = SubmissionTestSerializer(many=True)

  class Meta:
    model = Submission
    fields = ('id', 'tests', )
    read_only_fields = ('id', 'tests',)


class SubmissionConsoleDataSerializer(serializers.ModelSerializer):
  """
  Bulk serializer for the code console. Returns the full nested tree:
  submission → files → comments (with rubricComment data).
  Eliminates the N+1 fetch waterfall on the frontend.
  """
  files = SubmissionFileWithNestedCommentsSerializer(many=True, read_only=True)
  students = serializers.SlugRelatedField(many=True, slug_field='email', queryset=User.objects.all())
  grader = serializers.SlugRelatedField(many=False, slug_field='email',
                                        queryset=User.objects.all(), required=False, allow_null=True)
  dateEdited = serializers.SerializerMethodField()

  class Meta:
    model = Submission
    fields = ('id', 'assignment', 'students', 'grader', 'isFinalized', 'dateEdited',
              'grade', 'queueOrderKey', 'dateUploaded', 'files', 'tests',
              'questionIsOpen', 'questionIsRegrade', 'questionText',
              'questionDate', 'responseDate', 'testRunsCompleted', 'lateDayCreditsUsed')
    read_only_fields = fields

  @extend_schema_field(serializers.DateTimeField)
  def get_dateEdited(self, obj):
    tz = ZoneInfo(obj.assignment.course.timezone)
    return obj.dateEdited.astimezone(tz)

  def to_representation(self, obj):
    ret = super().to_representation(obj)
    # Mirror retrieve's anonymization: when the caller cannot view unanonymized
    # submissions, strip student identities. The grader is the viewer themselves
    # so it stays.
    if self.context.get('anonymize'):
      ret['students'] = []
    return ret


class StudentConsoleDataSerializer(serializers.ModelSerializer):
  """
  Student version of the console data serializer.
  When feedback is not released, returns files without comments and masks grades.
  """
  files = serializers.SerializerMethodField()
  students = serializers.SlugRelatedField(many=True, slug_field='email', queryset=User.objects.all())
  hasGrader = serializers.SerializerMethodField()

  class Meta:
    model = Submission
    fields = ('id', 'assignment', 'students', 'isFinalized', 'dateUploaded',
              'files', 'grade', 'hasGrader', 'tests', 'testRunsCompleted',
              'questionIsOpen', 'questionIsRegrade', 'questionText',
              'questionDate', 'responseDate', 'lateDayCreditsUsed')
    read_only_fields = fields

  @extend_schema_field(serializers.BooleanField)
  def get_hasGrader(self, obj):
    return obj.grader is not None

  @extend_schema_field(SubmissionFileWithNestedCommentsSerializer(many=True))
  def get_files(self, obj):
    if feedbackOpenForSubmission(obj):
      return SubmissionFileWithNestedCommentsSerializer(obj.files.all(), many=True).data
    else:
      return SubmissionFileWithoutCommentsSerializer(obj.files.all(), many=True).data

  def to_representation(self, obj):
    ret = super().to_representation(obj)
    assignment = obj.assignment
    # Feedback axis open for THIS submission and grades not hidden
    can_view_feedback = gradesVisibleForSubmission(obj)
    if not can_view_feedback:
      ret['grade'] = None
    # Hide draft responses
    if obj.questionIsOpen:
      ret['questionResponse'] = ''
      ret['responseDate'] = None
    return ret
