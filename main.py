import argparse
import sys

from rich.console import Console

from storage.json_storage import load_data, save_data
from cli.commands import (
    cmd_add_user, cmd_list_users,
    cmd_add_project, cmd_list_projects,
    cmd_add_task, cmd_list_tasks, cmd_complete_task,
)

console = Console()


def main():
    users, projects = load_data()

    parser = argparse.ArgumentParser(
        description="Project Management CLI",
        epilog="Data is automatically saved after each successful command"
    )
    sub = parser.add_subparsers(dest="command", required=True)

    # add-user
    p = sub.add_parser("add-user", help="Create new user")
    p.add_argument("--name", required=True)
    p.set_defaults(func=cmd_add_user)

    # list-users
    p = sub.add_parser("list-users", help="Show all users")
    p.set_defaults(func=cmd_list_users)

    # add-project
    p = sub.add_parser("add-project", help="Create project for a user")
    p.add_argument("--user", required=True)
    p.add_argument("--title", required=True)
    p.set_defaults(func=cmd_add_project)

    # list-projects
    p = sub.add_parser("list-projects", help="List projects (optionally by user)")
    p.add_argument("--user", help="Filter by user name")
    p.set_defaults(func=cmd_list_projects)

    # add-task
    p = sub.add_parser("add-task", help="Add task to project")
    p.add_argument("--project", required=True)
    p.add_argument("--title", required=True)
    p.add_argument("--due", help="Due date YYYY-MM-DD")
    p.set_defaults(func=cmd_add_task)

    # list-tasks
    p = sub.add_parser("list-tasks", help="Show tasks of a project")
    p.add_argument("--project", required=True)
    p.set_defaults(func=cmd_list_tasks)

    # complete-task
    p = sub.add_parser("complete-task", help="Mark task as done")
    p.add_argument("--project", required=True)
    p.add_argument("--task", required=True)
    p.set_defaults(func=cmd_complete_task)

    args = parser.parse_args()

    try:
        args.func(args, users, projects)
        save_data(users, projects)
    except Exception as e:
        console.print(f"\n[red]Error:[/] {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()