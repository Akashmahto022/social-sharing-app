from fastapi import FastAPI, HTTPException
from app.schema import Postcreate
from app.db import Post, create_db_and_tables, get_async_session

from sqlalchemy.ext.asyncio import AsyncSession
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    await create_db_and_tables()
    yield

app = FastAPI(lifespan=lifespan)

text_posts = {
    1: {
        "title": "My First Post",
        "content": "Hello everyone! This is my first post."
    },
    2: {
        "title": "Learning Python",
        "content": "Started learning Python today. It's really interesting."
    },
    3: {
        "title": "Weekend Plans",
        "content": "Planning to spend my weekend learning new technologies."
    },
    4: {
        "title": "New Project",
        "content": "Excited to start working on my new backend project."
    },
    5: {
        "title": "Coding Journey",
        "content": "Every day is a new opportunity to improve my coding skills."
    },
    6: {
        "title": "FastAPI Development",
        "content": "Building my first REST API using FastAPI and Python."
    },
    7: {
        "title": "Morning Motivation",
        "content": "Consistency is the key to achieving your goals."
    },
    8: {
        "title": "Database Design",
        "content": "Learning how to design efficient database schemas."
    },
    9: {
        "title": "Software Engineering",
        "content": "Writing clean and maintainable code is an important skill."
    },
    10: {
        "title": "Artificial Intelligence",
        "content": "Exploring the possibilities of AI in software development."
    },
    11: {
        "title": "Git and GitHub",
        "content": "Learning version control and collaborative development."
    },
    12: {
        "title": "Linux Basics",
        "content": "Practicing Linux commands and server management."
    },
    13: {
        "title": "Cloud Computing",
        "content": "Started exploring cloud infrastructure and deployment."
    },
    14: {
        "title": "Docker Containers",
        "content": "Learning how to containerize applications using Docker."
    },
    15: {
        "title": "System Design",
        "content": "Understanding how scalable applications are designed."
    },
    16: {
        "title": "Backend Development",
        "content": "Working on authentication and authorization features."
    },
    17: {
        "title": "Productive Day",
        "content": "Completed all my development tasks for today."
    },
    18: {
        "title": "Bug Fixed",
        "content": "Finally resolved a bug that took hours to debug."
    },
    19: {
        "title": "Learning Never Stops",
        "content": "Technology keeps evolving, and so should developers."
    },
    20: {
        "title": "Project Completed",
        "content": "Successfully completed and deployed my latest project."
    }
}


@app.get("/post") 
def get_all_post(limit: int = None):
    if limit:
        return list(text_posts.values())[:limit]
    return text_posts
 

@app.get("/posts/{id}")
def get_post(id: int):
    if id not in text_posts:
        raise HTTPException(status_code=404, detail="post not found")
    return text_posts.get(id)


@app.post("/posts")
def create_post(post: Postcreate):
    if not post:
        return "post is required"

    new_post = {"title": post.title, "content": post.content}
    text_posts[max(text_posts.keys())+1] = new_post
    return new_post


@app.delete("/post")
def delete_post(id: int):
    if not id:
        return "Id is required to delete any post"

    text_posts.pop(id)
    return "your post has been deleted"