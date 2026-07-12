from django import forms


class JobForm(forms.Form):
    Full_Name = forms.CharField(
        label="Full Name",
        max_length=200,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter your full name'})
    )

    Email = forms.EmailField(
        label="Email",
        required=False,
        widget=forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Enter your email'})
    )

    Phone_Number = forms.CharField(
        label="Phone Number",
        max_length=15,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter your phone number'})
    )

    Tell_Us_About_Yourself = forms.CharField(
        label="Tell Us About Yourself",
        widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Please provide a brief introduction about yourself'}),
        label_suffix='(Please provide a brief introduction about yourself)'
    )

    Address = forms.CharField(
        label="Address",
        max_length=300,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter your address'})
    )

    Postal_Address = forms.CharField(
        label="Postal Address",
        max_length=300,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter your postal address'})
    )

    Postal_Code = forms.CharField(
        label="Postal Code",
        max_length=10,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter your postal code'})
    )

    Any_Past_Experience = forms.ChoiceField(
        label="Any Past Experience",
        choices=[('Yes', 'Yes'), ('No', 'No')],
        widget=forms.RadioSelect(attrs={'class': 'form-check-input'})
    )

    Past_Experience_Details = forms.CharField(
        label="Past Experience Details",
        widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Please provide details of your past experience'}),
        label_suffix='(Please provide details of your past experience)',
        required=False
    )

    Current_Salary = forms.DecimalField(
        label="Current Salary",
        max_digits=10,
        decimal_places=2,
        widget=forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Enter your current salary'})
    )

    Expected_Salary = forms.DecimalField(
        label="Expected Salary",
        max_digits=10,
        decimal_places=2,
        widget=forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Enter your expected salary'})
    )

    Joining_Date = forms.DateField(
        label="Joining Date",
        widget=forms.DateInput(attrs={'class': 'form-control', 'type': 'date'})
    )
