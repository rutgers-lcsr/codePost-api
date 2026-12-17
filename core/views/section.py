# Copyright © 2026 Rutgers, the State University of New Jersey. All rights reserved except as defined by the Rutgers Non-Commercial License, included with this software.
from core.models import Section, Submission, Assignment

from core.serializers.section import SectionSerializer
from core.serializers.submission import AnonymousSubmissionSerializer, AnonymousSubmissionSerializerWithoutFiles, SubmissionSerializer, SubmissionSerializerWithoutFiles

from core.views.template import ListProtectedViewSet
from rest_framework.permissions import IsAuthenticated
from core.permissions.permissions import SectionPermissions
from core.permissions.helpers import returnForbidden, canViewUnanonymizedSubmissions

from rest_framework.response import Response

from rest_framework.decorators import action
from drf_spectacular.utils import extend_schema, OpenApiParameter

class SectionViewSet(ListProtectedViewSet):
  """
  list:
  Return a list of all the sections.

  create:
  Create a new section.

  retrieve:
  Return the given section.

  update:
  Update a section.

  partial_update:
  Update a section.

  delete:
  Delete a section.
  """
  queryset = Section.objects.all()
  serializer_class = SectionSerializer
  permission_classes = (IsAuthenticated, SectionPermissions)

  @extend_schema(
      responses=SubmissionSerializer(many=True),
      parameters=[
          OpenApiParameter(name="assignment", required=True, type=int, location=OpenApiParameter.QUERY),
          OpenApiParameter(name="compact", required=False, type=str, location=OpenApiParameter.QUERY,
                           description="If set to '1', return submissions without nested file data."),
      ],
  )
  @action(detail=True, methods=["GET"])
  def submissions(self, request, pk=None):
    """
    Grab submissions corresponding to students in a section
    """
    user = self.request.user
    section = self.get_object()
    aid = self.request.query_params.get('assignment', None)
    course = section.course

    if not aid:
        return returnForbidden()

    try:
        assignment = Assignment.objects.get(id=int(aid))
    except Assignment.DoesNotExist:
        return returnForbidden()

    compact = self.request.query_params.get('compact', None)
    isCompact = compact is not None and compact != '0'

    # select_related/prefetch_related mirror the assignment submissions action: the serializer
    # walks grader, assignment->course, students, files (+ per-file comments/edit), and tests.
    # compact skips the files entirely — their contents can be hundreds of MB per assignment.
    submissions = (
        Submission.objects.filter(students__in=section.students.all(), assignment=assignment)
        .select_related('grader', 'assignment__course')
        .prefetch_related('students', 'tests')
    )
    if not isCompact:
        submissions = submissions.prefetch_related('files', 'files__comments', 'files__edit')

    if assignment.anonymousGrading and not canViewUnanonymizedSubmissions(user, course):
        serializerClass = AnonymousSubmissionSerializerWithoutFiles if isCompact else AnonymousSubmissionSerializer
    else:
        serializerClass = SubmissionSerializerWithoutFiles if isCompact else SubmissionSerializer
    serializer = serializerClass(submissions, many=True, context={'request': request})

    return Response(serializer.data)


