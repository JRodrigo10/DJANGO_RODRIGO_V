from django.contrib.auth import authenticate, login
from django.http import JsonResponse
from django.shortcuts import redirect, render
from django.urls import reverse


def home_view(request):
    return render(request, "index.html")


def validar_view(request):
    """
    POST: valida usuario/contraseña y devuelve JSON con la URL de redirección.
    GET: envía al formulario de inicio (evita plantilla login.html inexistente).
    """
    if request.method == "GET":
        return redirect("home")

    username = (request.POST.get("username") or "").strip()
    password = request.POST.get("password") or ""

    if not username or not password:
        return JsonResponse(
            {"success": False, "error": "Ingresa usuario y contraseña."},
            status=400,
        )

    user = authenticate(request, username=username, password=password)
    if user is None:
        return JsonResponse(
            {"success": False, "error": "Usuario o contraseña incorrectos."},
            status=401,
        )

    login(request, user)

    if user.is_superuser:
        redirect_url = reverse("admin:index")
    else:
        redirect_url = reverse("backend:dashboard_home")

    return JsonResponse({"success": True, "redirect_url": redirect_url})