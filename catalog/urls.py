from rest_framework.routers import DefaultRouter
from . import  views


router = DefaultRouter()
router.register('categories', views.CategeryViewset)
router.register('products', views.ProductViewset)

urlpatterns = router.urls