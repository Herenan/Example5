from fastapi import FastAPI, HTTPException, Response, status
from pydantic import BaseModel

# --- Setup ---
app = FastAPI()

# Pydantic model สำหรับ validation ข้อมูลที่รับเข้ามา
class NoteSchema(BaseModel):
    title: str
    content: str

# In-memory database
notes_db = {
    1: {"title": "Meeting Summary", "content": "Discussed Q3 goals."},
    2: {"title": "Shopping List", "content": "Milk, Bread, Eggs."},
}

# --- API Endpoints ---

# 1. Command: Read All Notes
@app.get("/notes")
async def get_all_notes():
    return notes_db

# 2. Command: Read a Single Note
@app.get("/notes/{note_id}")
async def get_note(note_id: int):
    if note_id not in notes_db:
        raise HTTPException(status_code=404, detail="Note not found")
    return notes_db[note_id]

# 3. Command: Create a New Note
@app.post("/notes", status_code=status.HTTP_201_CREATED)
async def create_note(note: NoteSchema):
    new_note_id = max(notes_db.keys()) + 1
    notes_db[new_note_id] = note.model_dump()
    return {"id": new_note_id, **notes_db[new_note_id]}

# 4. Command: Update a Note
@app.put("/notes/{note_id}")
async def update_note(note_id: int, note: NoteSchema):
    if note_id not in notes_db:
        raise HTTPException(status_code=404, detail="Note not found")
    
    notes_db[note_id] = note.model_dump()
    return {"id": note_id, **notes_db[note_id]}

# 5. Command: Delete a Note
@app.delete("/notes/{note_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_note(note_id: int):
    if note_id not in notes_db:
        raise HTTPException(status_code=404, detail="Note not found")
    
    del notes_db[note_id]
    # เมื่อใช้ status 204 ไม่ต้อง return body
    return Response(status_code=status.HTTP_204_NO_CONTENT)