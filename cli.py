import argparse

def create_parser():
    parser = argparse.ArgumentParser(description="Project Tracker CLI Tool")
    
    subparsers = parser.add_subparsers(dest="command")
    
    add_user = subparsers.add_parser("add-user")
    add_user.add_argument("--name", required=True)
    
    add_project = subparsers.add_parser("add-project")
    add_project.add_argument("--user", required=True)
    add_project.add_argument("--title", required=True)
    
    
    add_task = subparsers.add_parser("add-task")
    add_task.add_argument("--project", required=True)
    add_task.add_argument("--title", required=True)

    return parser