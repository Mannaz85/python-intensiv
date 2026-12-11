"""
Abstrakte Basisklasse
"""

from abc import ABC, abstractmethod


class PaymentProcessor(ABC):
    """Defnition aller Payment Klassen"""

    def send_email_to_boss(self):
        """Eine Methode die nicht abstrakt ist..."""
        print("sending email to the BOSS...")

    @abstractmethod
    def pay(self) -> bool: ...

    @abstractmethod
    def cancel(self) -> bool: ...


class PaypalPaymentProcessor(PaymentProcessor):
    def pay(self) -> bool:
        """Bezahlen via paypal"""
        return True

    def cancel(self) -> bool:
        """Rollback via paypal."""
        return True


p = PaypalPaymentProcessor()
print(p.send_email_to_boss())

######


class Processor:
    def __init__(self, manufacturer: str, cores: int) -> None:
        self.manufacturer = manufacturer
        self.cores = cores

    def show_info(self):
        print(f"Hersteller: {self.manufacturer} \nKerne: {self.cores}")

    def __str__(self):
        return f"Hersteller: {self.manufacturer} \nKerne: {self.cores}"

    def __repr__(self):
        value_list = ",".join([f"{k}={v!r}" for k, v in vars(self).items()])
        return f"<{self.__class__.__name__}({value_list})>"


class Computer:
    def __init__(self, name: str, processor: Processor) -> None:
        self.name = name
        self.processor = processor

    def show_info(self):
        # str({self.processor})
        print(f"Name: {self.name} \nProzessor: {self.processor}")

    def upgrade_processor(self, new_processor: Processor):
        self.processor = new_processor

    def __str__(self) -> str:
        """Wird immer ausgerufen, wenn das Produkt geprinted wird.
        Öffentliche Repräsentation für den End-Nutzer."""
        return f"{self.processor}"

    def __repr__(self):
        value_list = ",".join([f"{k}={v!r}" for k, v in vars(self).items()])
        return f"<{self.__class__.__name__}({value_list})>"


processor = Processor("Intel", 4)
computer = Computer(name="Office-PC", processor=processor)


computer.show_info()
print(repr(computer))
