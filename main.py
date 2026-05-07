class Encapsulation:
    def __init__(self):
        self.__private_variable = 0
        self.public_variable = 0

    def get_private_variable(self):
        return self.__private_variable

    def set_private_variable(self, value):
        self.__private_variable = value

    def get_public_variable(self):
        return self.public_variable

    def set_public_variable(self, value):
        self.public_variable = value

encapsulation = Encapsulation()
encapsulation.set_private_variable(10)
encapsulation.set_public_variable(20)

print(encapsulation.get_private_variable())  # 10
print(encapsulation.get_public_variable())   # 20
```

```python
class Encapsulation:
    def __init__(self):
        self.__private_variable = 0
        self.public_variable = 0

    def get_private_variable(self):
        return self.__private_variable

    def set_private_variable(self, value):
        self.__private_variable = value

    def get_public_variable(self):
        return self.public_variable

    def set_public_variable(self, value):
        self.public_variable = value

class Main:
    def __init__(self):
        self.encapsulation = Encapsulation()

    def main(self):
        self.encapsulation.set_private_variable(10)
        self.encapsulation.set_public_variable(20)

        print(self.encapsulation.get_private_variable())  # 10
        print(self.encapsulation.get_public_variable())   # 20

main = Main()
main.main()
