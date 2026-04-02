import sys
import os
import json

config_path = os.path.expanduser("~/.note/notes.json")

if not os.path.isfile(config_path ):
    os.makedirs(os.path.expanduser("~/.note"), exist_ok=True)
    with open(config_path , 'w') as f:
        json.dump([{
            "paths":{

            }
        }], f)

    print("NOTE: Config fail sozdn uspershno")
# else:
#     print("NOTE: Config fail incilizarevn uspeshno uspershno")
with open(config_path, 'r') as f:
    content = f.read()
    config = json.loads(content) if content.strip() else [{"paths": {}}]



args = sys.argv[1:]  


if not args:
    print("note <command>")
elif args[0] == "init":
    cwd = os.getcwd()
    
    with open(config_path, 'r') as f:
        config = json.load(f)

    project_name = os.path.basename(cwd)
    project_path = os.path.expanduser(f"~/.note/{project_name}")
    notes_path = os.path.join(project_path, "notes.json")
    history_path = os.path.join(project_path, "history.json")
    paths = config[0]["paths"]
    os.makedirs(project_path, exist_ok=True)
    if not os.path.isfile(notes_path):
        with open(notes_path, 'w') as f:
            json.dump([{}], f)

    if not os.path.isfile(history_path):
        with open(history_path, 'w') as f:
            json.dump([{}], f)
  
    if cwd in paths:
        print(f"NOTE: {cwd} uje initializirovan")
    else:
        paths[cwd] = [f"~/.note/{project_name}"]
        with open(config_path, 'w') as f:
            json.dump(config, f, indent=2)
        print(f"NOTE: {cwd} uspeshno initializirovan")
elif args[0] == "add":
    cwd = os.getcwd()
    project_name = os.path.basename(cwd)
    project_path = os.path.expanduser(f"~/.note/{project_name}")
    notes_path = os.path.join(project_path, "notes.json")

    if not os.path.isfile(notes_path):
        print(f"NOTE: snachala vypolni 'note init'")
    elif len(args) < 2:
        print('NOTE: Ispolzovaniye: note add "tekst"')
    else:
        text = ' '.join(args[1:]).strip('"')

        with open(notes_path, 'r') as f:
            notes = json.load(f)

        new_note = {
            "id": len(notes) + 1,
            "text": text,
            "date": str(os.popen("date").read().strip())
        }

        notes.append(new_note)

        with open(notes_path, 'w') as f:
            json.dump(notes, f, indent=2)

        print(f"NOTE: dobavleno [{new_note['id']}] {text}")
elif args[0] == 'list':
    cwd = os.getcwd()
    project_name = os.path.basename(cwd)
    project_path = os.path.expanduser(f"~/.note/{project_name}")
    notes_path = os.path.join(project_path, "notes.json")

    if not os.path.isfile(notes_path):
        print("NOTE: snachala vypolni 'note init'")
    else:
        with open(notes_path, 'r') as f:
            notes = json.load(f)

        if not notes:
            print("NOTE: zametok net")
        else:
            for note in notes:
                print(f"[{note['id']}] {note['date']} — {note['text']}")