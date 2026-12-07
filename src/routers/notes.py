import sqlite3

from fastapi import APIRouter, Depends, HTTPException
from database.connection import get_db
from src.models.note import NoteCreate, NoteUpdate

router = APIRouter(
    tags=["Notes"]
)

@router.get("/notes")
def get_all_notes(connection: sqlite3.Connection = Depends(get_db)):
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM notes;")
    notes = cursor.fetchall()
    return [dict(note) for note in notes]

@router.get("/notes/{note_id}")
def get_note(note_id: int, connection: sqlite3.Connection = Depends(get_db)):
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM notes WHERE note_id = ?;", (note_id,))
    note = cursor.fetchone()
    if note is None:
        raise HTTPException(status_code=404, detail="Note not found.")
    return dict(note)

@router.post("/notes", status_code=201)
def add_a_note(note: NoteCreate, connection: sqlite3.Connection = Depends(get_db)):
    cursor = connection.cursor()
    cursor.execute("INSERT INTO notes (heading, content) VALUES (?, ?);", (note.heading, note.content))
    connection.commit()
    note_id = cursor.lastrowid
    cursor.execute("SELECT * FROM notes WHERE note_id = ?;", (note_id,))
    new_note = cursor.fetchone()
    return dict(new_note)

@router.put("/notes/{note_id}")
def update_note(note_id: int, note: NoteUpdate, connection: sqlite3.Connection = Depends(get_db)):
    cursor = connection.cursor()
    cursor.execute("UPDATE notes SET heading = ?, content = ?, updated_at = CURRENT_TIMESTAMP WHERE note_id = ?;", (note.heading, note.content, note_id))
    if cursor.rowcount == 0:
        raise HTTPException(status_code=404, detail="Note not found.")
    connection.commit()
    cursor.execute("SELECT * FROM notes WHERE note_id = ?;", (note_id,))
    updated_note = cursor.fetchone()
    return dict(updated_note)

@router.delete("/notes/{note_id}")
def delete_note(note_id: int, connection: sqlite3.Connection = Depends(get_db)):
    cursor = connection.cursor()
    cursor.execute("DELETE FROM notes WHERE note_id = ?;", (note_id,))
    if cursor.rowcount == 0:
        raise HTTPException(status_code=404, detail="Note not found.")
    connection.commit()
    return None
