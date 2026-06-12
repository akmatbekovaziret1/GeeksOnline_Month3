hw_table = """
    CREATE TABLE IF NOT EXISTS Homeworks(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        homework_description TEXT NOT NULL,
        max_possible_grade INT NOT NULL
    )
"""

insert_hw = """
    INSERT INTO Homeworks (homework_description) VALUES(?) (max_possible_grade) VALUES(?)
"""
select_hw  = "SELECT * FROM Homeworks"

update_hw = "UPDATE Homeworks SET homework_description  = ? max_possible_grade = ? WHERE id =?"

delete_task = "DELETE FROM Homeworks WHERE id = ?"

