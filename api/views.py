from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404

from .models import Mentor, Consultation
from .serialization import MentorSerializer, ConsultationSerializer


# MENTOR API


@api_view(['POST'])
def add_mentor(request):
    serializer = MentorSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
def list_mentors(request):
   
    email = request.query_params.get('email')

    if email:
        mentor = get_object_or_404(Mentor, email=email)
        serializer = MentorSerializer(mentor)
        return Response(serializer.data, status=status.HTTP_200_OK)

    mentors = Mentor.objects.all()
    serializer = MentorSerializer(mentors, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(['PUT', 'PATCH'])
def update_mentor(request, mentor_id):
    mentor = get_object_or_404(Mentor, id=mentor_id)

    serializer = MentorSerializer(
        mentor,
        data=request.data,
        partial=(request.method == 'PATCH')
    )

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_200_OK)

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['DELETE'])
def delete_mentor(request, mentor_id):
    mentor = get_object_or_404(Mentor, id=mentor_id)
    mentor.delete()
    return Response(
        {"message": "Mentor deleted successfully"},
        status=status.HTTP_204_NO_CONTENT
    )



# CONSULTATION APIs 


@api_view(['POST'])
def add_consultation(request):
    serializer = ConsultationSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(
            {
                "message": "Consultation created successfully",
                "data": serializer.data
            },
            status=status.HTTP_201_CREATED
        )
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
def list_consultations(request):
    
    user_name = request.query_params.get('user_name')
    mentor_id = request.query_params.get('mentor_id')

    consultations = Consultation.objects.all()

    if user_name:
        consultations = consultations.filter(user_name=user_name)

    if mentor_id:
        consultations = consultations.filter(mentor_id=mentor_id)

    serializer = ConsultationSerializer(consultations, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(['PUT', 'PATCH'])
def update_consultation(request, consultation_id):
    consultation = get_object_or_404(Consultation, id=consultation_id)

    serializer = ConsultationSerializer(
        consultation,
        data=request.data,
        partial=(request.method == 'PATCH')
    )

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_200_OK)

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['DELETE'])
def delete_consultation(request, consultation_id):
    consultation = get_object_or_404(Consultation, id=consultation_id)
    consultation.delete()
    return Response(
        {"message": "Consultation deleted successfully"},
        status=status.HTTP_204_NO_CONTENT
    )
