from fastapi import FastAPI, HTTPException
import uvicorn
from pydantic import BaseModel
from typing import List

class Blog(BaseModel):
    id: int
    title: str
    description: str
    category: str

class BlogCreate(BaseModel):
    title: str
    description: str
    category: str

app = FastAPI()

blogs: List[Blog] = []

@app.get("/", response_model=List[Blog])
def get_all_blogs():
    return blogs

@app.post("/add-blogs", response_model=dict)
def create_blog(blog: BlogCreate):
    if not blog.title.strip() or not blog.description.strip() or not blog.category.strip():
        raise HTTPException(status_code=400, detail="All fields are required")
    if any(existing_blog.title == blog.title for existing_blog in blogs):
        raise HTTPException(status_code=400, detail="Blog with this title already exists")
    try:
        new_blog = Blog(id=len(blogs) + 1, title=blog.title, 
                        description=blog.description, category=blog.category)
        blogs.append(new_blog)
        return {"message": "Blog added successfully", "blog": new_blog}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Something went wrong: {str(e)}")

@app.get("/blog/{id}", response_model=Blog)
def get_blog_by_id(id: int):
    blog = next((blog for blog in blogs if blog.id == id), None)
    if blog is None:
        raise HTTPException(status_code=404, detail="Blog not found")
    return blog

@app.put("/update-blog/{id}", response_model=dict)
def update_blog(id: int, update_blog: BlogCreate):
    for existing_blog in blogs:
        if existing_blog.id == id:
            existing_blog.title = update_blog.title
            existing_blog.description = update_blog.description
            existing_blog.category = update_blog.category
            return {"message": "Blog updated successfully", "blog": existing_blog}
    raise HTTPException(status_code=404, detail="Blog not found")

@app.get("/blog-category/{category}", response_model=List[Blog])
def get_blog_by_category(category: str):
    result = [blog for blog in blogs if blog.category == category]
    if not result:
        raise HTTPException(status_code=404, detail="No blogs found for this category")
    return result

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
