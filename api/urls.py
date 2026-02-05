from django.urls import path
from .views import (add_mentor,list_mentors,update_mentor,delete_mentor,
add_consultation,list_consultations,update_consultation,delete_consultation,
)

urlpatterns = [
    # Mentor
    path("mentors/", list_mentors),
    path("mentors/add/", add_mentor),
    path("mentors/update/<int:mentor_id>/", update_mentor),
    path("mentors/delete/<int:mentor_id>/", delete_mentor),

    # Consultation
    path("consultations/", list_consultations),
    path("consultations/add/", add_consultation),
    path("consultations/update/<int:consultation_id>/", update_consultation),
    path("consultations/delete/<int:consultation_id>/", delete_consultation),
]
