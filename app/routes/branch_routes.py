# /branch/new

# /branchid=id

# /branch/update

# /delete/branchid=id

# /search=query

import sqlalchemy as sq
from flask import Blueprint
from db.connection import engine
from sqlalchemy import select
from sqlalchemy.orm import Session
from db.models import Branch

branch = Blueprint('branch', __name__)

@branch.route("/branch", methods=["GET"])
def get_all_branch():

    with Session(engine) as session:
        statement = select(Branch)

        result = session.execute(statement)

        for bo in result.scalars():
            print(f"{bo.id} {bo.name} {bo.address} {bo.email} {bo.phone}")

    return 'success'


@branch.route("/branch/<int:id>", methods=["GET"])
def get_branch(id):

    with Session(engine) as session:
        statement = select(Branch).where(Branch.id == id)
        
        result = session.execute(statement)

        for bo in result.scalars():
            print(f"{bo.id} {bo.name} {bo.address} {bo.email} {bo.phone}")

    return str(id)

# @branch.route("/branch/update/<int:id>", methods=["PATCH"])
# def update_branch():
