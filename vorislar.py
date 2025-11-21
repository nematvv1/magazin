# 1 single vors
# class Parent:
#     def display (self):
#         print('ota class')
#
# class Child(Parent):
#     def show(self):
#         print("bola class")


# 2 multiple
# class Parent1:
#     def method1(self):
#         print('parent1')
#
# class Parent2:
#     def method2(self):
#         print('parent2')
#
# class Child(Parent1,Parent2):
#     pass

# 3 Multilevl
#
# class Grandparent:
#     def method1(self):
#         print('grandparend')
#
# class Parent(Grandparent):
#     def method2(self):
#         print('parent')
#
# class Child(Parent):
#     def method3(self):
#         print('parent')

# 4 ierarxic

# class Parent:
#     def method(self):
#         print('parend')
#
# class Child1(Parent):
#     pass
#
# class Child2(Parent):
#     pass

# 5 gibrid

class Gybrid:
    def method(self):
        print('gybrid')

class Parent1(Gybrid):
    pass
class Parent2(Gybrid):
    pass

class Child(Parent1,Parent2):
    pass



