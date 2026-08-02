from typing import List, Optional

from specialization import Specialization
from utility import input_is_valid


class OperationsManager:
    def __init__(self) -> None:
        self.specs: List[Specialization] = []

    def _find_specialization(self, name: str) -> Optional[Specialization]:
        full_name = f"Specialization {name}"
        for spec in self.specs:
            if spec.name == full_name:
                return spec
        return None

    def print_menu(self) -> int:
        print("Program Options:")
        messages = [
            "1) Add new patient",
            "2) Print all patients",
            "3) Get next patient",
            "4) Remove a leaving patient",
            "5) End the program",
        ]
        print("\n".join(messages))
        msg = f"\nEnter your choice from 1 to {len(messages)} : "
        return input_is_valid(msg, 1, len(messages))

    def run(self) -> None:
        choice = self.print_menu()
        while True:
            if choice == 1:
                spec_name = input("Enter specialization: ").strip()
                patient_name = input("Enter patient name: ").strip()
                patient_status = input_is_valid("Enter status (0 stable / 1 priority / 2 critical): ", 0, 2)
                spec_obj = self._find_specialization(spec_name)
                if spec_obj is None:
                    spec_obj = Specialization(spec_name)
                    self.specs.append(spec_obj)
                spec_obj.add_new_patient(patient_name, patient_status)

            elif choice == 2:
                if not self.specs:
                    print("No specializations available.")
                else:
                    print("All specializations and their patients :")
                    for spec in self.specs:
                        print(spec)
                        spec.print_patients()
                        print()

            elif choice == 3:
                spec_name = input("Enter specialization: ").strip()
                spec = self._find_specialization(spec_name)
                if spec is None:
                    print("There is no Specialization with this name")
                else:
                    spec.get_next_patient()

            elif choice == 4:
                spec_name = input("Enter specialization: ").strip()
                patient_name = input("Enter patient name: ").strip()
                spec = self._find_specialization(spec_name)
                if spec is None:
                    print("There is no Specialization with this name")
                else:
                    removed = spec.remove_patient(patient_name)
                    if not removed:
                        print("No patient with such a name in this Specialization!")
                    spec.print_patients()

            elif choice == 5:
                print("Exiting program. Goodbye.")
                break

            else:
                print("Invalid choice. Please select a valid option.")

            choice = self.print_menu()
