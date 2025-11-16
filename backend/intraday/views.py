from rest_framework.views import APIView
from rest_framework.response import Response
from .models import StockData, TradeSignal
from .serializers import TradeSignalSerializer
from .algorithms import moving_average_strategy
import pandas as pd

class GenerateSignalView(APIView):
    def get(self, request, symbol):
        queryset = StockData.objects.filter(symbol=symbol).order_by('timestamp')[:50]
        if not queryset.exists():
            return Response({'error': 'No data for symbol'}, status=404)

        df = pd.DataFrame(list(queryset.values()))
        df_signal = moving_average_strategy(df)

        latest_signal = df_signal.iloc[-1]
        signal_obj = TradeSignal.objects.create(
            symbol=symbol,
            signal=latest_signal['signal'],
            price=latest_signal['close_price']
        )
        serializer = TradeSignalSerializer(signal_obj)

        return Response(serializer.data)

