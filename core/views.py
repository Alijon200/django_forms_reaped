from django.shortcuts import render, redirect
from .models import Expense
from .forms import ExpenseForm
from django.contrib import messages


# Create your views here.
def index(request):
    expenses = Expense.objects.all()
    sum = 0
    count = 0
    for expense in expenses:
        sum += expense.amount
        count += 1


    context = {
        'jami_miqdori': sum,
        'jami_soni': count,
        'expenses': expenses
    }

    return render(request, 'core/index.html', context)


def add_expense(request):
    if request.method == 'POST':
        form = ExpenseForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Xarajat muvaffaqiyatli qo'shildi.")
    return redirect('index')       



def delete_expense(request, expense_id):

    if request.method == 'POST':
        expense = Expense.objects.get(id=expense_id)
        expense.delete()
        messages.success(request, "Xarajat muvaffaqiyatli o'chirildi.")
    return redirect('index')
    


   
   