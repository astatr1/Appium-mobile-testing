class SingletonMeta(type):
    _instances = {}

    def __call__(cls, *args, **kwargs):
        if cls not in cls._instances:
            instance = super().__call__(*args, **kwargs)
            cls._instances[cls] = instance
        return cls._instances[cls]

    @classmethod
    def clear_instance(cls, singleton_class):
        cls._instances.pop(singleton_class, None)

    @classmethod
    def get_instance(cls, singleton_class):
        return cls._instances.get(singleton_class)
