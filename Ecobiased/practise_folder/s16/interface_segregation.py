from abc import ABC, abstractmethod

# example 1
# voilates ISP
class WorkInterface(ABC):

    @abstractmethod
    def work(self):
        pass

    @abstractmethod
    def eat(self):
        pass


class HumanWorkable(WorkInterface):

    def work(self):
        print("Human cam work")

    def eat(self):
        print("Human can eat")


class RobotWorkable(WorkInterface):

    def work(self):
        print("Robot can work")

    def eat(self):
        raise NotImplementedError('Robot can not eat')


# follow ISP

class Worable(ABC):

    @abstractmethod
    def work(self):
        pass


class Eatable(ABC):

    @abstractmethod
    def eat(self):
        pass


class HumanWorker(Worable, Eatable):

    def work(self):
        print("Human worked can work")

    def eat(self):
        print("Human worker can eat")


class RobotWorker(Worable):

    def work(self):
        print("Robot worker can work")


# example 2

# Violates ISP

class PrintScan(ABC):

    @abstractmethod
    def printable(self):
        pass

    @abstractmethod
    def scanable(self):
        pass


class MultiPrintScan(PrintScan):

    def printable(self):
        print("Printing...")

    def scanable(self):
        print("scaning...")


class SinglePurposePrint(PrintScan):

    def printable(self):
        print("printing...")

    def scanable(self):
        raise NotImplementedError('Single purpose printer can not scan')


# follow ISP

class Printable(ABC):

    @abstractmethod
    def can_print(self):
        pass


class Scanable(ABC):

    @abstractmethod
    def can_scan(self):
        pass


class MultiPrintScan(Printable, Scanable):

    def can_print(self):
        print("It can print")

    def can_scan(self):
        print("It can scan")


class SinglePrintScan(Printable):

    def can_print(self):
        print("It can print only...")