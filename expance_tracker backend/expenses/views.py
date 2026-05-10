from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from expenses.models import Expense
from expenses.serializers import ExpenseSerializer

@api_view(['GET'])
def get_expenses(request):
    # Support filtering by category
    category = request.query_params.get('category')
    expenses = Expense.objects.all().order_by('-date', '-created_at')
    
    if category:
        expenses = expenses.filter(category__iexact=category)
        
    serializer = ExpenseSerializer(expenses, many=True)
    return Response(serializer.data)

@api_view(['POST'])
def create_expense(request):
    # Using request.data directly with ModelSerializer as requested
    # (can also use request.data.get() for specific manual field overrides if needed)
    serializer = ExpenseSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['PUT'])
def update_expense(request, pk):
    try:
        expense = Expense.objects.get(pk=pk)
    except Expense.DoesNotExist:
        return Response({'error': 'Expense not found'}, status=status.HTTP_404_NOT_FOUND)
    
    serializer = ExpenseSerializer(expense, data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['DELETE'])
def delete_expense(request, pk):
    try:
        expense = Expense.objects.get(pk=pk)
    except Expense.DoesNotExist:
        return Response({'error': 'Expense not found'}, status=status.HTTP_404_NOT_FOUND)
    
    expense.delete()
    return Response({'message': 'Expense deleted successfully'}, status=status.HTTP_204_NO_CONTENT)
