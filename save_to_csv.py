def save_to_csv(result, filename="history.csv"):
    file_exists = os.path.isfile(filename)

    with open(filename, mode="a", newline="") as file:
        writer = csv.writer(file)

        # Only write the column headers the first time the file is created
        if not file_exists:
            writer.writerow([
                "CIDR",
                "Subnet Mask",
                "Network",
                "First Usable",
                "Last Usable",
                "Broadcast",
                "Usable Hosts",
            ])

        writer.writerow([
            result["cidr"],
            result["subnet_mask"],
            result["network"],
            result["first_usable"],
            result["last_usable"],
            result["broadcast"],
            result["usable_hosts"],
        ])

def main():
    print("=== Subnet Calculator ===")
    while True:
        user_input = input("\nEnter IP/CIDR (or 'q' to quit): ").strip()
        if user_input.lower() == "q":
            print("Bye!")
            break

        try:
            result = calculate_subnet(user_input)
        except ValueError as e:
            print(f"Error: {e}")
            continue

        print(f"\nResults for {result['cidr']}")
        print(f"  Subnet Mask  : {result['subnet_mask']}")
        print(f"  Network      : {result['network']}")
        print(f"  First Usable : {result['first_usable']}")
        print(f"  Last Usable  : {result['last_usable']}")
        print(f"  Broadcast    : {result['broadcast']}")
        print(f"  Usable Hosts : {result['usable_hosts']}")

        save_choice = input("\nSave to history.csv? (y/n): ").strip().lower()
        if save_choice == "y":
            save_to_csv(result)
            print("Saved to history.csv.")


if __name__ == "__main__":
    main()