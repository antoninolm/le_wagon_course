class Student:

    # class attribute
    #class attribute, shared by any instance of the class and the class itself
    #Student.school = lewagon
    school = 'lewagon'

    # initializer of instance attributes
    '''
    Contructor syntax, it specifies how the Class will be built, with which attributes
    '''
    def __init__(self, name, age): # Note the `self` parameter
        '''
        self is the instance itself (the kevin or brian variable), which has two attributes (name, age)
        when calling an instance's attributes use the syntax <instance>.name/age
        '''

        self.name = name.capitalize()
        self.age = age
        '''
        when changing the code, you need to import again the package
        therefore we use the following on ipython:
        In [1]: %load_ext autoreload
        In [2]: %autoreload 2
        To see the changes in the constructor, you must reload the instance
        '''
    #Instance Method
    #to call it you don't need the self argument in the method call
    #because in python f(x,y) = x.f(x)
    '''Student.says(kevin,'Hello')
    kevin.says('Hello')
    '''
    def says(self, something):
        print(f'{self.name} says {something}')

    #Create an instance from a Method
    @classmethod
    def from_birthyear(cls, name, year):
        from datetime import date
        age = date.today().year-year
        return cls(name, age)


#Class Inheritance
#we create a sub-class, which inherits the characteristics of the previous one
#for this reason we put Student in the paranthesis, Student is an input
class DataStudent(Student):
    #Like Student, this new class has a class attribute, shared by all instances
    #DataStudent.cursus = datescience
    cursus ='datascience'
    def __init__(self, name, age, batch):
        super().__init__(name, age)
        self.batch = batch
    #you need to import the class again
