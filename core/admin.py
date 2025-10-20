from django.contrib import admin, messages
from .models import Expense
from unfold.admin import ModelAdmin
from django.contrib.auth.models import User
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from unfold.forms import UserChangeForm, UserCreationForm, AdminAuthenticationForm


admin.site.unregister(User)


@admin.register(User)
class UserAdmin(BaseUserAdmin, ModelAdmin):
    form = UserChangeForm
    add_form = UserCreationForm
    change_password_form = AdminAuthenticationForm



@admin.register(Expense)
class ExpenseAdmin(ModelAdmin):
    list_display = ('description', 'amount', 'category', 'status', 'created_at')
    list_filter = ('category', 'created_at')
    search_fields = ('description', 'category')
    actions = ['statusni_yangilash']


    @admin.action(description='Statusni eski qilish')
    def statusni_yangilash(self, request, queryset):
        queryset.update(status='eski')
        messages.success(request, "Tanlangan xarajatlarning statusi 'eski' ga o'zgartirildi.")