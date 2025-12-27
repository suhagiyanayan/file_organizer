from django import forms

class FolderPathForm(forms.Form):
    folder_path = forms.CharField(label='Enter Folder Path', max_length=500, widget=forms.TextInput(attrs={'placeholder': 'e.g. C:\\Test\\Demo\\Folder'}))