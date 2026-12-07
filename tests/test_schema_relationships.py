
from database.schema_inspector import get_database_relationships


def test_relationships():

    print("\nReading Database Relationships...\n")

    relationships = get_database_relationships()

    if relationships is None:
        print("Could not retrieve relationships.")
        return

    for item in relationships:

        print(
            f"{item['table']}.{item['column']} "
            f"--> {item['constraint']}"
        )

        if item["referenced_table"]:
            print(
                f"    References: "
                f"{item['referenced_table']}."
                f"{item['referenced_column']}"
            )


if __name__ == "__main__":
    test_relationships()
