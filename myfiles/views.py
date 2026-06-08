from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import ContactForm
from .models import KursAriza


def ariza_view(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data

            KursAriza.objects.create(
                full_name=data['full_name'],
                phone_no=data['phone_no'],
                age=data['age'],
                direction=data['direction'],
                have_experiment=data['have_experiment'],
                addition=data['addition']
            )

            messages.success(request, "Arizangiz muvaffaqiyatli qabul qilindi!")
            return redirect('ariza')
    else:
        form = ContactForm()

    return render(request, 'ariza.html', {'form': form})
