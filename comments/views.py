from django.contrib import messages
from django.core.exceptions import ValidationError
from django.db.models import Avg, Count
from django.shortcuts import get_object_or_404, redirect, render
from django.utils.text import slugify

from comments.models import Answer, Category, Comment, Reaction, Report

def get_session_key(request):
    if not request.session.session_key:
        request.session.create()
    return request.session.session_key


def is_owner(request, comment):
    return bool(comment.session_key) and comment.session_key == request.session.session_key

def save_or_error(request, obj, ok_text):
    """Перевіряє валідатори моделі (рейтинг 1-5, унікальність, choices) і зберігає."""
    try:
        obj.full_clean()
        obj.save()
    except ValidationError as e:
        errors = e.message_dict if hasattr(e, "error_dict") else {"": e.messages}
        messages.error(request, "; ".join(m for msgs in errors.values() for m in msgs))
    else:
        messages.success(request, ok_text)


def crud(request):
    if request.method == "POST":
        action = request.POST.get("action")

        # ---------- CATEGORY ----------
        if action == "create_category":
            name = request.POST.get("name", "").strip()
            slug = slugify(request.POST.get("slug", "").strip() or name, allow_unicode=True)
            category = Category(
                name=name,
                slug=slug,
                description=request.POST.get("description", "").strip(),
                is_active=request.POST.get("is_active") == "on",
            )
            save_or_error(request, category, "Категорію успішно додано!")

        # ---------- COMMENT ----------
        elif action == "create_comment":
            comment = Comment(
                name=request.POST.get("name", "").strip(),
                email=request.POST.get("email", "").strip(),
                description=request.POST.get("description", "").strip(),
                rating=request.POST.get("rating") or None,
                category_id=request.POST.get("category_id") or None,
                is_published=request.POST.get("is_published") == "on",
                session_key=get_session_key(request),
            )
            save_or_error(request, comment, "Відгук успішно додано!")

        elif action == "update_comment":
            comment = get_object_or_404(Comment, id=request.POST.get("comment_id"))
            if not is_owner(request, comment):
              messages.error(request, "Ви можете змінювати лише власні відгуки.")
            else:
              comment.name = request.POST.get("name", "").strip()
              comment.email = request.POST.get("email", "").strip()
              comment.rating = request.POST.get("rating") or None
              comment.category_id = request.POST.get("category_id") or None
              comment.description = request.POST.get("description", "").strip()
              comment.is_published = request.POST.get("is_published") == "on"
              save_or_error(request, comment, "Відгук успішно оновлено!")

        elif action == "delete_comment":
            comment = get_object_or_404(Comment, id=request.POST.get("comment_id"))
            if not is_owner(request, comment):
              messages.error(request, "Ви можете видаляти лише власні відгуки.")
            else:
              comment.delete()
              messages.success(request, "Відгук видалено разом з відповідями.")

        # ---------- ANSWER ----------
        elif action == "create_answer":
            comment = get_object_or_404(Comment, id=request.POST.get("comment_id"))
            answer = Answer(
                comment=comment,
                name=request.POST.get("name", "").strip(),
                description=request.POST.get("description", "").strip(),
                is_published=request.POST.get("is_published") == "on",
                session_key=get_session_key(request),
            )
            save_or_error(request, answer, "Відповідь успішно додано!")

        elif action == "update_answer":
            answer = get_object_or_404(Answer, id=request.POST.get("answer_id"))
            if not is_owner(request, comment):
              messages.error(request, "Ви можете змінювати лише власні відповіді.")
            else:
              answer.name = request.POST.get("name", "").strip()
              answer.description = request.POST.get("description", "").strip()
              answer.is_published = request.POST.get("is_published") == "on"
              save_or_error(request, answer, "Відповідь успішно оновлено!")

        elif action == "delete_answer":
            if not is_owner(request,comment):
                messsages.error(request,"Ви можете видаляти лише власні відповіді")
            else:
              answer = get_object_or_404(Answer, id=request.POST.get("answer_id"))
              answer.delete()
              messages.success(request, "Відповідь видалено.")

        # ---------- REACTION (повторне натискання знімає реакцію) ----------
        elif action == "react":
            comment = get_object_or_404(Comment, id=request.POST.get("comment_id"))
            if not request.session.session_key:
                request.session.create()
            reaction, created = Reaction.objects.get_or_create(
                comment=comment,
                session_key=request.session.session_key,
                defaults={"ip_address": request.META.get("REMOTE_ADDR")},
            )
            if created:
                messages.success(request, "Дякуємо, реакцію враховано.")
            else:
                reaction.delete()
                messages.success(request, "Реакцію прибрано.")

        # ---------- REPORT ----------
        elif action == "report":
            comment = get_object_or_404(Comment, id=request.POST.get("comment_id"))
            report = Report(
                comment=comment,
                reason=request.POST.get("reason", "other"),
                details=request.POST.get("details", "").strip(),
            )
            save_or_error(request, report, "Скаргу надіслано на модерацію.")

        else:
            messages.error(request, "Невідома дія.")

        return redirect("comments")  # після POST завжди редірект, F5 не дублює форму

    # ---------- GET: показ сторінки ----------
    comments = (
        Comment.objects.select_related("category")
        .prefetch_related("answers")
        .annotate(
            reactions_count=Count("reactions", distinct=True),
            reports_count=Count("reports", distinct=True),
        )
    )
    categories = Category.objects.filter(is_active=True).annotate(
        comments_count=Count("comments")
    )
    avg = Comment.objects.filter(is_published=True).aggregate(avg=Avg("rating"))["avg"]

    return render(request, "comment.html", {
        "title": "Відгуки",
        "comments": comments,
        "categories": categories,
        "avg_rating": round(avg, 1) if avg else "—",
        "session_key": request.session.session_key,
    })