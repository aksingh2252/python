from langchain_core.documents import Document
import os 
from langchain_community.document_loaders import TextLoader

# os.makedirs("Rag_data/Example.txt",exist_ok=True)
doc= Document(

    page_content =" This is the main context to create the Rag model",

    metadata={

        "Source":"Example.txt",
        "page":2,
        "Author":"Ankit Singh",
        "Date":"2027-01-01"

        }
)

sample_content={
    "Rag_data/python_intro.txt":"""
    Python is a high-level, interpreted programming language.
    It was created by Guido van Rossum and released in 1991.
    Python is widely used in web development, data science,
    artificial intelligence, machine learning, and automation.
    It has a simple syntax that makes it easy for beginners to learn.


    Artificial Intelligence is a branch of computer science
    that focuses on creating intelligent machines.
    Machine Learning is a subset of Artificial Intelligence.
    It allows computers to learn patterns from data without
    being explicitly programmed for every task.
    Deep Learning uses neural networks to solve complex problems
    such as image recognition, speech recognition, and NLP.
    Python is one of the most popular languages for AI and ML
    because of libraries like NumPy, Pandas, TensorFlow, and PyTorch.
"""
}


for filepath,context in sample_content.items():
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    with open(filepath,'w',encoding="utf-8")as f:
        f.write(context)


# print(doc)
loader=TextLoader("Rag_data/python_intro.txt",encoding="utf-8")
document=loader.load()
print(document)




