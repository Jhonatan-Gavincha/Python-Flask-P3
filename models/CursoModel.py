from config.database import get_connection
import mysql.connector

class CursoModel:
    @staticmethod
    def get_all():
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM cursos")
        cursos = cursor.fetchall()
        cursor.close()
        conn.close()
        return cursos

    @staticmethod
    def get_by_id(id):
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM cursos WHERE id = %s", (id,))
        curso = cursor.fetchone()
        cursor.close()
        conn.close()
        return curso

    @staticmethod
    def create(nombre_curso, instructor, creditos, cupo_maximo):
        conn = get_connection()
        cursor = conn.cursor()
        query = "INSERT INTO cursos (nombre_curso, instructor, creditos, cupo_maximo) VALUES (%s, %s, %s, %s)"
        cursor.execute(query, (nombre_curso, instructor, creditos, cupo_maximo))
        conn.commit()
        cursor.close()
        conn.close()

    @staticmethod
    def update(id, nombre_curso, instructor, creditos, cupo_maximo):
        conn = get_connection()
        cursor = conn.cursor()
        query = "UPDATE cursos SET nombre_curso = %s, instructor = %s, creditos = %s, cupo_maximo = %s WHERE id = %s"
        cursor.execute(query, (nombre_curso, instructor, creditos, cupo_maximo, id))
        conn.commit()
        cursor.close()
        conn.close()

    @staticmethod
    def delete(id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM cursos WHERE id = %s", (id,))
        conn.commit()
        cursor.close()
        conn.close()