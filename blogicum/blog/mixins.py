from django.shortcuts import redirect


class AuthorRequiredMixin:
    """Проверить, что текущий пользователь — автор объекта.

    Ставится ПОСЛЕ LoginRequiredMixin в MRO, чтобы сначала
    отработала проверка авторизации.
    """

    def dispatch(self, request, *args, **kwargs):
        obj = self.get_object()
        if obj.author != request.user:
            return redirect('blog:post_detail', post_id=obj.pk)
        return super().dispatch(request, *args, **kwargs)


class CommentAuthorRequiredMixin:
    """Проверить, что текущий пользователь — автор комментария."""

    def dispatch(self, request, *args, **kwargs):
        comment = self.get_object()
        if comment.author != request.user:
            return redirect('blog:post_detail', post_id=comment.post_id)
        return super().dispatch(request, *args, **kwargs)
