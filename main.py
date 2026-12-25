"""Menu-driven entry point for the Single-Qubit Gates & Bloch Sphere project."""

from src.quantum_gates import (
    GATES,
    run_experiment,
    run_hzh,
    run_cancellation,
    run_sign_spotter,
)


def show_menu():
    print("\n" + "=" * 58)
    print("       SINGLE-QUBIT GATES & BLOCH SPHERE")
    print("=" * 58)
    print("1. Apply X gate")
    print("2. Apply Y gate")
    print("3. Apply Z gate")
    print("4. Apply Hadamard (H) gate")
    print("5. Run H-Z-H experiment")
    print("6. Test gate-pair cancellation (X-X and H-H)")
    print("7. Compare |+> and |-> (superposition sign spotter)")
    print("8. Apply a custom gate sequence")
    print("0. Exit")
    print("-" * 58)


def main():
    while True:
        show_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "0":
            print("Thank you for exploring quantum gates. Goodbye!")
            break
        elif choice in {"1", "2", "3", "4"}:
            gate = {"1": "X", "2": "Y", "3": "Z", "4": "H"}[choice]
            run_experiment(GATES[gate], [gate])
        elif choice == "5":
            run_hzh()
        elif choice == "6":
            run_cancellation()
        elif choice == "7":
            run_sign_spotter()
        elif choice == "8":
            sequence = input("Enter gates separated by spaces (example: H Z H): ").upper().split()
            if not sequence or any(g not in GATES for g in sequence):
                print("Invalid sequence. Use only X, Y, Z and H.")
            else:
                run_experiment("Custom gate sequence", sequence)
        else:
            print("Invalid choice. Please select an option from the menu.")


if __name__ == "__main__":
    main()
