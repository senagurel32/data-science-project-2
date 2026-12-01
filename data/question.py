import psycopg2

## Bu değeri localinde çalışırken kendi passwordün yap. Ama kodu pushlarken 'postgres' olarak bırak.
password = 'postgres'


def connect_db():
    conn = psycopg2.connect(
    host="localhost",
    port=5432,
    database="code2work_sql_project2",
    user="postgres",
    password=password)
    return conn


def question_1_query():
    connection = connect_db()
    cursor = connection.cursor()
    cursor.execute('SELECT * FROM students WHERE age > 22')
    data = cursor.fetchall()
    cursor.close()
    connection.close()
    return data


def question_2_query():
    connection = connect_db()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM courses WHERE category = 'Veritabanı'")
    data = cursor.fetchall()
    cursor.close()
    connection.close()
    return data


def question_3_query():
    connection = connect_db()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM students WHERE first_name LIKE 'A%'")
    data = cursor.fetchall()
    cursor.close()
    connection.close()
    return data


def question_4_query():
    connection = connect_db()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM courses WHERE course_name LIKE '%SQL%'")
    data = cursor.fetchall()
    cursor.close()
    connection.close()
    return data


def question_5_query():
    connection = connect_db()
    cursor = connection.cursor()
    cursor.execute('SELECT * FROM students WHERE age BETWEEN 22 AND 24;')
    data = cursor.fetchall()
    cursor.close()
    connection.close()
    return data


def question_6_query():
    connection = connect_db()
    cursor = connection.cursor()
    cursor.execute('SELECT students.first_name, students.last_name FROM students JOIN enrollments ON students.student_id = enrollments.student_id GROUP BY students.student_id, students.first_name, students.last_name ORDER BY students.student_id ASC;')
    data = cursor.fetchall()
    cursor.close()
    connection.close()
    return data


def question_7_query():
    connection = connect_db()
    cursor = connection.cursor()
    cursor.execute("SELECT courses.course_name, COUNT(enrollments.student_id) AS student_count FROM courses INNER JOIN enrollments ON courses.course_id = enrollments.course_id WHERE courses.category = 'Veritabanı' GROUP BY courses.course_name, courses.course_id ORDER BY courses.course_id ASC;")
    data = cursor.fetchall()
    cursor.close()
    connection.close()
    return data


def question_8_query():
    connection = connect_db()
    cursor = connection.cursor()
    cursor.execute('SELECT courses.course_name, instructors.name AS instructor_name FROM courses JOIN course_instructors ON courses.course_id = course_instructors.course_id JOIN instructors ON course_instructors.instructor_id= instructors.instructor_id ORDER BY courses.course_id ASC;')
    data = cursor.fetchall()
    cursor.close()
    connection.close()
    return data


def question_9_query():
    connection = connect_db()
    cursor = connection.cursor()
    cursor.execute('SELECT students.* FROM students LEFT JOIN enrollments ON students.student_id = enrollments.student_id WHERE enrollments.student_id IS NULL;')
    data = cursor.fetchall()
    cursor.close()
    connection.close()
    return data


def question_10_query():
    connection = connect_db()
    cursor = connection.cursor()
    cursor.execute('SELECT courses.course_name, AVG(students.age) AS avg_age FROM courses JOIN enrollments ON courses.course_id = enrollments.course_id JOIN students ON enrollments.student_id = students.student_id GROUP BY courses.course_id, courses.course_name ORDER BY courses.course_name ASC; ')
    data = cursor.fetchall()
    cursor.close()
    connection.close()
    return data


def question_11_query():
    connection = connect_db()
    cursor = connection.cursor()
    cursor.execute('SELECT students.first_name, students.last_name, COUNT (enrollments.course_id) AS total_courses FROM students JOIN enrollments ON students.student_id = enrollments.student_id GROUP BY students.student_id, students.first_name, students.last_name ORDER BY students.student_id ASC;')
    data = cursor.fetchall()
    cursor.close()
    connection.close()
    return data


def question_12_query():
    connection = connect_db()
    cursor = connection.cursor()
    cursor.execute('SELECT instructors.name AS instructor_name, COUNT(course_instructors.course_id) AS total_courses FROM instructors JOIN course_instructors ON instructors.instructor_id = course_instructors.instructor_id GROUP BY instructors.instructor_id, instructors.name HAVING COUNT(course_instructors.course_id) > 1;')
    data = cursor.fetchall()
    cursor.close()
    connection.close()
    return data


def question_13_query():
    connection = connect_db()
    cursor = connection.cursor()
    cursor.execute('SELECT courses.course_name, COUNT(DISTINCT enrollments.student_id) AS unique_students FROM courses JOIN enrollments ON courses.course_id = enrollments.course_id GROUP BY courses.course_id, courses.course_name ORDER BY courses.course_name ASC; ')
    data = cursor.fetchall()
    cursor.close()
    connection.close()
    return data


def question_14_query():
    connection = connect_db()
    cursor = connection.cursor()
    cursor.execute("SELECT students.first_name, students.last_name FROM students JOIN enrollments ON students.student_id = enrollments.student_id JOIN courses ON enrollments.course_id = courses.course_id WHERE courses.course_name IN('SQL Temelleri', 'İleri SQL') GROUP BY students.student_id, students.first_name, students.last_name HAVING COUNT(DISTINCT courses.course_id) = 2;")
    data = cursor.fetchall()
    cursor.close()
    connection.close()
    return data


def question_15_query():
    connection = connect_db()
    cursor = connection.cursor()
    cursor.execute('SELECT students.first_name, students.last_name, courses.course_name, instructors.name AS instructor_name, enrollments.enrollment_date FROM students JOIN enrollments ON students.student_id = enrollments.student_id JOIN courses ON courses.course_id = enrollments.course_id JOIN course_instructors ON courses.course_id = course_instructors.course_id JOIN instructors ON instructors.instructor_id = course_instructors.instructor_id ORDER BY enrollments.enrollment_id ASC;')
    data = cursor.fetchall()
    cursor.close()
    connection.close()
    return data