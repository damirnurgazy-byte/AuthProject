from django.contrib.auth.forms import UserCreationForm, UserChangeForm

from .models import CastomUser 
class CastomUserCreationForm(UserCreationForm):
    class Meta:
        model = CastomUser
        fields = ('username', 'email', 'bio', 'phone_namber', 'birth_date', 'avatar')


class CastomUserChangeForm(UserChangeForm):
    class Meta:
        model = CastomUser
        fields = ('username', 'email', 'bio', 'phone_namber', 'birth_date', 'avatar')