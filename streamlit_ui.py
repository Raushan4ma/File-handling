import streamlit as st
from pathlib import Path
import os


st.set_page_config(page_title="File Handling System", layout="centered")

st.title("📁 File Handling Management System")


# SHOW FILES
def read_files():
    p = Path('.')
    items = list(p.rglob('*'))

    if items:
        st.subheader("Available Files & Folders")

        for index, file in enumerate(items):
            st.write(f"{index + 1}. {file}")

    else:
        st.warning("No files found!")


# SIDEBAR MENU
menu = st.sidebar.selectbox(
    "Choose Operation",
    [
        "Create File",
        "Read File",
        "Update File",
        "Delete File",
        "Rename File",
        "Create Folder",
        "Delete Folder",
        "Show Files"
    ]
)


# CREATE FILE
if menu == "Create File":

    st.header("Create File")

    file_name = st.text_input("Enter file name")

    content = st.text_area("Enter file content")

    if st.button("Create"):

        p = Path(file_name)

        if p.exists():
            st.error("File already exists!")

        else:

            with open(file_name, 'w') as file:
                file.write(content)

            st.success("File created successfully!")


# READ FILE
elif menu == "Read File":

    st.header("Read File")

    file_name = st.text_input("Enter file name")

    if st.button("Read"):

        p = Path(file_name)

        if p.exists():

            with open(file_name, 'r') as file:
                st.text(file.read())

        else:
            st.error("File not found!")


# UPDATE FILE
elif menu == "Update File":

    st.header("Update File")

    file_name = st.text_input("Enter file name")

    option = st.radio(
        "Choose Update Type",
        ["Overwrite", "Append"]
    )

    content = st.text_area("Enter content")

    if st.button("Update"):

        p = Path(file_name)

        if p.exists():

            if option == "Overwrite":

                with open(file_name, 'w') as file:
                    file.write(content)

            else:

                with open(file_name, 'a') as file:
                    file.write("\n" + content)

            st.success("File updated successfully!")

        else:
            st.error("File not found!")


# DELETE FILE
elif menu == "Delete File":

    st.header("Delete File")

    file_name = st.text_input("Enter file name")

    if st.button("Delete"):

        p = Path(file_name)

        if p.exists():

            os.remove(p)

            st.success("File deleted successfully!")

        else:
            st.error("File not found!")


# RENAME FILE
elif menu == "Rename File":

    st.header("Rename File")

    old_name = st.text_input("Old file name")

    new_name = st.text_input("New file name")

    if st.button("Rename"):

        p = Path(old_name)

        if p.exists():

            p.rename(new_name)

            st.success("File renamed successfully!")

        else:
            st.error("File not found!")


# CREATE FOLDER
elif menu == "Create Folder":

    st.header("Create Folder")

    folder_name = st.text_input("Folder name")

    if st.button("Create Folder"):

        p = Path(folder_name)

        if p.exists():

            st.error("Folder already exists!")

        else:

            p.mkdir()

            st.success("Folder created successfully!")


# DELETE FOLDER
elif menu == "Delete Folder":

    st.header("Delete Folder")

    folder_name = st.text_input("Folder name")

    if st.button("Delete Folder"):

        p = Path(folder_name)

        if p.exists():

            p.rmdir()

            st.success("Folder deleted successfully!")

        else:
            st.error("Folder not found!")


# SHOW FILES
elif menu == "Show Files":

    read_files()