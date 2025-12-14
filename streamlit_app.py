import streamlit as st
from database import SessionLocal
from models import AppUser, Member, Room, Staff

db = SessionLocal()

# ---------- SESSION ----------
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
    st.session_state.role = None

# ---------- LOGIN ----------
def login():
    st.title("🔐 Hostel Management Login")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        user = db.query(AppUser).filter_by(
            username=username,
            password=password
        ).first()

        if user:
            st.session_state.logged_in = True
            st.session_state.role = user.role
            st.success("Login Successful")
            st.rerun()
        else:
            st.error("Invalid username or password")

# ---------- LOGOUT ----------
def logout():
    st.session_state.logged_in = False
    st.session_state.role = None
    st.rerun()

# ---------- MAIN ----------
if not st.session_state.logged_in:
    login()

else:
    st.sidebar.success(f"Logged in as {st.session_state.role.upper()}")
    st.sidebar.button("Logout", on_click=logout)

    # ---------- ADMIN ----------
    if st.session_state.role == "admin":
        menu = st.sidebar.selectbox(
            "Admin Menu",
            ["View Members", "Add Member", "View Rooms", "Add Staff"]
        )

        if menu == "View Members":
            members = db.query(Member).all()
            st.table([
                {"ID": m.member_id, "Email": m.email, "Status": m.status}
                for m in members
            ])

        elif menu == "Add Member":
            email = st.text_input("Email")
            status = st.selectbox("Status", ["Active", "Inactive"])

            if st.button("Save"):
                db.add(Member(email=email, status=status))
                db.commit()
                st.success("Member Added")

        elif menu == "View Rooms":
            rooms = db.query(Room).all()
            st.table([
                {"Room": r.room_number, "Type": r.room_type}
                for r in rooms
            ])

        elif menu == "Add Staff":
            name = st.text_input("Staff Name")
            role = st.text_input("Role")

            if st.button("Add Staff"):
                db.add(Staff(name=name, role=role))
                db.commit()
                st.success("Staff Added")

    # ---------- USER (READ ONLY) ----------
    else:
        menu = st.sidebar.selectbox(
            "User Menu",
            ["View Members", "View Rooms", "View Staff"]
        )

        if menu == "View Members":
            members = db.query(Member).all()
            st.table([
                {"ID": m.member_id, "Status": m.status}
                for m in members
            ])

        elif menu == "View Rooms":
            rooms = db.query(Room).all()
            st.table([
                {"Room": r.room_number, "Available": r.availability}
                for r in rooms
            ])

        elif menu == "View Staff":
            staff = db.query(Staff).all()
            st.table([
                {"Name": s.name, "Role": s.role}
                for s in staff
            ])
