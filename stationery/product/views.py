from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db.models import F, Sum

from .models import Item, Category
from .forms import ItemForm, CategoryForm


def dashboard(request):
    items = Item.objects.all()
    total_items = items.count()
    total_categories = Category.objects.count()
    total_quantity = items.aggregate(total_quantity=Sum('quantity'))['total_quantity'] or 0
    out_of_stock = items.filter(quantity=0).count()
    low_stock = items.filter(quantity__gt=0, quantity__lte=F('low_stock_threshold')).count()
    in_stock = total_items - out_of_stock - low_stock
    latest_item = items.order_by('-created_at').first()
    recent_items = items.order_by('-created_at')[:8]

    context = {
        'total_items': total_items,
        'total_categories': total_categories,
        'total_quantity': total_quantity,
        'in_stock': in_stock,
        'low_stock': low_stock,
        'out_of_stock': out_of_stock,
        'latest_item': latest_item,
        'recent_items': recent_items,
    }
    return render(request, 'product/dashboard.html', context)


def item_list(request):
    items = Item.objects.select_related('category').all()

    query = request.GET.get('q', '').strip()
    category_id = request.GET.get('category', '')
    status = request.GET.get('status', '')

    if query:
        items = items.filter(name__icontains=query)
    if category_id:
        items = items.filter(category_id=category_id)
    if status == 'in':
        items = items.filter(quantity__gt=F('low_stock_threshold'))
    elif status == 'low':
        items = items.filter(quantity__gt=0, quantity__lte=F('low_stock_threshold'))
    elif status == 'out':
        items = items.filter(quantity=0)

    context = {
        'items': items,
        'categories': Category.objects.all(),
        'query': query,
        'selected_category': category_id,
        'selected_status': status,
    }
    return render(request, 'product/item_list.html', context)


def item_add(request):
    if request.method == 'POST':
        form = ItemForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Item added successfully.')
            return redirect('item_list')
    else:
        form = ItemForm()
    return render(request, 'product/item_form.html', {'form': form, 'title': 'Add Item'})


def item_edit(request, pk):
    item = get_object_or_404(Item, pk=pk)
    if request.method == 'POST':
        form = ItemForm(request.POST, instance=item)
        if form.is_valid():
            form.save()
            messages.success(request, 'Item updated successfully.')
            return redirect('item_list')
    else:
        form = ItemForm(instance=item)
    return render(request, 'product/item_form.html', {'form': form, 'title': 'Edit Item', 'item': item})


def item_delete(request, pk):
    item = get_object_or_404(Item, pk=pk)
    if request.method == 'POST':
        item.delete()
        messages.success(request, 'Item deleted successfully.')
        return redirect('item_list')
    return render(request, 'product/item_confirm_delete.html', {'item': item})


def category_list(request):
    categories = Category.objects.all()
    return render(request, 'product/category_list.html', {'categories': categories})


def category_add(request):
    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Category added successfully.')
            return redirect('category_list')
    else:
        form = CategoryForm()
    return render(request, 'product/category_form.html', {'form': form, 'title': 'Add Category'})


def category_edit(request, pk):
    category = get_object_or_404(Category, pk=pk)
    if request.method == 'POST':
        form = CategoryForm(request.POST, instance=category)
        if form.is_valid():
            form.save()
            messages.success(request, 'Category updated successfully.')
            return redirect('category_list')
    else:
        form = CategoryForm(instance=category)
    return render(request, 'product/category_form.html', {'form': form, 'title': 'Edit Category'})


def category_delete(request, pk):
    category = get_object_or_404(Category, pk=pk)
    if request.method == 'POST':
        category.delete()
        messages.success(request, 'Category deleted successfully.')
        return redirect('category_list')
    return render(request, 'product/category_confirm_delete.html', {'category': category})


def reports(request):
    categories = Category.objects.all()
    data = []
    for c in categories:
        c_items = c.items.all()
        data.append({
            'category': c,
            'total': c_items.count(),
            'quantity_sum': sum(i.quantity for i in c_items),
        })
    return render(request, 'product/reports.html', {'data': data})


def settings_view(request):
    return render(request, 'product/settings.html')