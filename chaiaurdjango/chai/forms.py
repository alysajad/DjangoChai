from django import forms
from .models import chaiVarity

class chaiVarityForm(forms.Form):
    chai_varity=forms.ModelChoiceField(queryset=chaiVarity.objects.all(), label="Select Chai Variety")


#forms->views->urls->templates
#ModelChoiceField is used to create a dropdown list of all chaiVarity objects in the database
#The queryset parameter is used to specify the list of objects to be displayed in the dropdown
#csrf_token is used to prevent cross site request forgery attack
#In the template, we can access the selected chaiVarity object using form.cleaned_data['chai_varity'] in the view
#In the view, we can filter the Store objects based on the selected chaiVarity object using Store.objects.filter(chai_varieties=chai_variety)
#The form is submitted using the POST method and the selected chaiVarity object is retrieved from the form data
#The form is rendered in the template using {{ form.as_p }} which displays the form fields as paragraphs
#The stores variable is passed to the template to display the list of stores that sell the selected chai variety
#The form is validated using form.is_valid() method which checks if the form data is valid
#If the form is not valid, the form is re-rendered with the error messages
#If the form is valid, the selected chaiVarity object is retrieved from the form data using form.cleaned_data['chai_varity']
#The stores variable is initialized to None to handle the case when the form is not submitted yet
#The form is created using chaiVarityForm() to display the dropdown list of chai varieties
#The view function is named chai_store_view and is mapped to the URL /chai/chai_stores/ in the urls.py file