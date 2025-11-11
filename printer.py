class Printable:
    def print_document(self, document):
        pass


class Scannable:
    def scan_document(self, document):
        pass


class Faxable:
    def fax_document(self, document):
        pass


# Implementing Classes
class BasicPrinter(Printable):
    def print_document(self, document):
        print(f"Printing: {document}")


class AdvancedPrinter(Printable, Scannable, Faxable):
    def print_document(self, document):
        print(f"Printing: {document}")

    def scan_document(self, document):
        print(f"Scanning: {document}")

    def fax_document(self, document):
        print(f"Faxing: {document}")


# Main call to test the code after ISP
if __name__ == '__main__':
    print(" Basic Printer Test:")
    basic_printer = BasicPrinter()
    basic_printer.print_document("Document_Basic.pdf")

    print(" Advanced Printer Test: ")
    advanced_printer = AdvancedPrinter()
    advanced_printer.print_document("Document_Advanced.pdf")
    advanced_printer.scan_document("Document_Advanced.pdf")
    advanced_printer.fax_document("Document_Advanced.pdf")
