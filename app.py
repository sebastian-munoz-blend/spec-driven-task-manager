from __future__ import annotations

from pathlib import Path

import streamlit as st

from task_manager.service import TaskService


DATA_PATH = Path(__file__).parent / "data" / "tasks.json"


def _filter_tasks(tasks, mode: str):
    if mode == "Pendientes":
        return [t for t in tasks if not t.completed]
    if mode == "Completadas":
        return [t for t in tasks if t.completed]
    return tasks


def main() -> None:
    st.set_page_config(page_title="Task Manager", page_icon="✅", layout="centered")
    st.title("Task Manager")
    st.caption("Tareas simples con persistencia local en JSON.")

    svc = TaskService(DATA_PATH)

    with st.form("add_task", clear_on_submit=True):
        title = st.text_input("Nueva tarea", placeholder="Ej: estudiar Streamlit")
        submitted = st.form_submit_button("Agregar")
        if submitted:
            svc.add(title)
            st.rerun()

    col1, col2 = st.columns([1, 1])
    with col1:
        filter_mode = st.selectbox("Filtro", ["Todas", "Pendientes", "Completadas"])
    with col2:
        st.write("")
        st.write("")
        refresh = st.button("Recargar")
        if refresh:
            st.rerun()

    tasks = svc.list()
    shown = _filter_tasks(tasks, filter_mode)

    st.subheader("Lista")
    if not shown:
        st.info("No hay tareas para mostrar con este filtro.")
        return

    for t in shown:
        row = st.columns([0.10, 0.70, 0.20])
        with row[0]:
            checked = st.checkbox(" ", value=t.completed, key=f"done:{t.id}")
        with row[1]:
            title_text = t.title if not checked else f"~~{t.title}~~"
            st.markdown(title_text)
            if t.created_at:
                st.caption(f"Creada: {t.created_at}")
        with row[2]:
            if st.button("Eliminar", key=f"del:{t.id}"):
                svc.delete(t.id)
                st.rerun()

        if checked != t.completed:
            svc.set_completed(t.id, checked)
            st.rerun()


if __name__ == "__main__":
    main()

