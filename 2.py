class Employee:
    def __init__(self, full_name, **kwargs):
        name, lastname = full_name.split()
        self.name = name
        self.lastname = lastname

        # Qo‘shimcha atributlar
        for key, value in kwargs.items():
            setattr(self, key, value)
