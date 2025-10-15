from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel
from typing import Optional, Dict
from datetime import datetime

app = FastAPI()

class Post(BaseModel):
    id: int
    title: str
    content: str
    author: str
    create_at: Optional[datetime] = None
    update_at: Optional[datetime] = None
    
class Postcreate(BaseModel):
    title: str
    content: str
    author: str
    
posts_db: Dict = {
    1: { 
        "title": "Wife that kill her military husband", 
        "content": "He is dead ", 
        "author": "Valentine"
        },
}

# create
@app.post("/posts")
def create_post(post: Postcreate):
    id = len(posts_db) +1
    posts_db[id] = {"title": post.title, "content": post.content, "author": post.author}
    return post
# get all post
@app.get("/posts")
def get_posts():
    return posts_db

# get single post
@app.get("/posts/{post_id}")
def get_post(post_id: int):
        if id in posts_db:
            return posts_db[post_id]
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="not found")
    
# get post by author
@app.get("/posts/{post_id}/{author}")
def get_author(post_id: int, author: str):
    if post_id in posts_db:
        return {
            "success": True,
            "message": posts_db[post_id][author]
            
        }

# update
@app.put("/posts/{post_id}")
def update_post(post_id: int, update_post: Postcreate):
    for post in posts_db:
        if post == post_id:
            posts_db[post]["title"] = update_post.title
            posts_db[post]["content"] = update_post.content
            posts_db[post]["author"] = update_post.author
            return post
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="post not found")

@app.delete("/posts/{post_id}")
def delete_post(post_id: int):
    for post in posts_db:
        if post == post_id:
            del post["id"]
            return {"message": "post deleted successfully"}