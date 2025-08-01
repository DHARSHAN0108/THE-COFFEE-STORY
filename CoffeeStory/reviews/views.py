from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Review
from .forms import ReviewForm

def home(request):
    """Render the home page"""
    return render(request, 'reviews/home.html')

def review_list(request):
    """Display all reviews"""
    reviews = Review.objects.all().order_by('-created_at')  # Newest first
    return render(request, 'reviews/review_list.html', {'reviews': reviews})

def add_review(request):
    """Handle review submission"""
    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save()
            messages.success(request, 'Your review has been submitted successfully!')
            return redirect('reviews:review_detail', pk=review.pk)  # Redirect to detail view
    else:
        form = ReviewForm()
    
    return render(request, 'reviews/add_review.html', {'form': form})

def review_detail(request, pk):
    """Show a single review in detail"""
    review = get_object_or_404(Review, pk=pk)  # Safer than direct get()
    return render(request, 'reviews/review_detail.html', {'review': review})