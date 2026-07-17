import django_mongodb_backend
import inspect
print('backend file:', django_mongodb_backend.__file__)
print('module dir entries containing ObjectId or id:')
for name in dir(django_mongodb_backend):
    if 'ObjectId' in name or 'id' in name.lower():
        print(name)
try:
    import django_mongodb_backend.fields as f
    print('\nfields module:', f)
    for name in dir(f):
        if 'ObjectId' in name or 'id' in name.lower():
            print(name)
except Exception as e:
    print('failed to inspect fields:', e)
