from django.core.exceptions import PermissionDenied

def rol_required(rol_permitted):
    def decorator(view_func):
        def _wrapped_view(request,*args,**kwargs):
            if request.user.is_authenticated and request.user.rol in rol_permitted:
                return view_func(request,*args,**kwargs)
            raise PermissionDenied
        return _wrapped_view
    return decorator