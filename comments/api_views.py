import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from .models import Comment, Category


@require_http_methods(["GET"])
def comments_list(request):
    comments = (
        Comment.objects
        .filter(is_published=True)
        .select_related("category")
        .order_by("-created_at")
    )

    data = []
    for c in comments:
        data.append({
            "id": c.id,
            "name": c.name,
            "email": c.email,
            "description": c.description,
            "rating": c.rating,
            "category": c.category.name if c.category else None,
            "created_at": c.created_at.isoformat(),
        })

    return JsonResponse({"comments": data})


@csrf_exempt
@require_http_methods(["POST"])
def comments_create(request):
    try:
        body = json.loads(request.body)
    except json.JSONDecodeError:
        return JsonResponse({"error": "Invalid JSON"}, status=400)

    name = body.get("name", "").strip()
    description = body.get("description", "").strip()
    rating = body.get("rating")
    email = body.get("email", "").strip()

    if not name or not description or not rating:
        return JsonResponse(
            {"error": "name, description и rating обязательны"},
            status=400
        )

    try:
        rating = int(rating)
        if rating < 1 or rating > 5:
            raise ValueError
    except (TypeError, ValueError):
        return JsonResponse({"error": "rating должен быть от 1 до 5"}, status=400)

    comment = Comment(
        name=name,
        email=email,
        description=description,
        rating=rating,
        is_published=True,
    )
    comment.save()

    return JsonResponse({
        "id": comment.id,
        "name": comment.name,
        "description": comment.description,
        "rating": comment.rating,
        "created_at": comment.created_at.isoformat(),
    }, status=201)