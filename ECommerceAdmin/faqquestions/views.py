from django.shortcuts import render, redirect, get_object_or_404
from .models import Questions
from django.contrib import messages

def questions_view(request):
    # Handle delete
    if request.method == 'POST' and 'delete' in request.POST:
        question_id = request.POST.get('delete')
        question = get_object_or_404(Questions, id=question_id)
        question.delete()
        messages.success(request, f"Question deleted successfully.")
        return redirect('questions')

    # Handle add or update
    if request.method == 'POST' and 'question' in request.POST:
        question_type = request.POST.get('question_type')
        question_text = request.POST.get('question').strip()
        answer_text = request.POST.get('answer').strip()
        editing_id = request.POST.get('editing_id')

        if editing_id:
            # Edit existing
            question_obj = get_object_or_404(Questions, id=editing_id)
            question_obj.question_type = question_type
            question_obj.question = question_text
            question_obj.answer = answer_text
            question_obj.save()
            messages.success(request, "Question updated successfully.")
        else:
            # Add new
            Questions.objects.create(
                question_type=question_type,
                question=question_text,
                answer=answer_text
            )
            messages.success(request, "Question added successfully.")
        return redirect('questions')

    # Handle edit (GET with ?edit=id)
    editing_question = None
    if request.GET.get('edit'):
        edit_id = request.GET.get('edit')
        editing_question = get_object_or_404(Questions, id=edit_id)

    questions = Questions.objects.all().order_by('id')

    return render(request, "faqquestions/add_questions.html", {
        'questions': questions,
        'question': editing_question
    })
