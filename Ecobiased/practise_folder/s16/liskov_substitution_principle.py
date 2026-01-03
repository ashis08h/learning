# violates lsp
class Bird:

    def fly(self):
        print("flying in the sky")


class Penguin(Bird):

    def fly(self):
        raise NotImplementError('penguin can not fly')


def make_bird_fly(bird: Bird):
    print(bird.fly())

# follow lsp

class Bird1:

    def make_sound(self):
        print("bird can sound")


class FlyingBird(Bird1):

    def fly(self):
        print('flying bird can fly')


class NonFlyingBird(Bird1):

    def walk(self):
        print('Non flying bird can walk')


class Sparrow(FlyingBird):
    def fly(self):
        print("sparrow can fly")


class Penguin1(NonFlyingBird):
    def walk(self):
        print("penguin can walk")


print(Sparrow().fly())
print(Penguin1().walk())