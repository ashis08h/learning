from django.urls import path
from .views import BookView, ManagerView, SaraswatiVidyaMandirView


urlpatterns = [
    path('books/', BookView.as_view(), name="books"),
    path('managers/', ManagerView.as_view(), name="managers"),
    path('saraswati_vidya_mandir/', SaraswatiVidyaMandirView.as_view(), name="saraswati_vidya_mandir")
]
