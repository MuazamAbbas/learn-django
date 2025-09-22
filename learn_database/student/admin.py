from django.contrib import admin
from student.models import Profile, Result

# Register your models here.
# Without decorator
# class ProfileAdmin(admin.ModelAdmin):
#     list_display = ('id', 'name', 'email', 'city')

# class ResultAdmin(admin.ModelAdmin):
#     list_display = ('stu_class', 'marks')

# admin.site.register(Profile, ProfileAdmin)
# admin.site.register(Result, ResultAdmin)

# With decorator
@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'email', 'city')

@admin.register(Result)
class ResultAdmin(admin.ModelAdmin):
    list_display = ('stu_class', 'marks')
