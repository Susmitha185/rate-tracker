from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Rate
from .serializers import RateSerializer


class RateListAPIView(APIView):

    def get(self, request):

        rates = Rate.objects.all()[:100]

        serializer = RateSerializer(
            rates,
            many=True
        )

        return Response(serializer.data)