-- PostgreSQL schema; dates are date, not locale-dependent strings.
CREATE TABLE app_user (
    user_id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name text NOT NULL,
    active boolean NOT NULL DEFAULT true
);
CREATE TABLE project (
    project_id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name text NOT NULL
);
CREATE TABLE project_member (
    project_id bigint REFERENCES project(project_id),
    user_id bigint REFERENCES app_user(user_id),
    role text NOT NULL CHECK (role IN ('member','manager')),
    PRIMARY KEY (project_id, user_id)
);
CREATE TABLE task (
    task_id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    project_id bigint NOT NULL REFERENCES project(project_id),
    assignee_id bigint,
    title varchar(200) NOT NULL CHECK (length(trim(title)) > 0),
    description text NOT NULL DEFAULT '',
    due_date date,
    status text NOT NULL DEFAULT 'NEW'
        CHECK (status IN ('NEW','IN_PROGRESS','DONE')),
    FOREIGN KEY (project_id, assignee_id)
        REFERENCES project_member(project_id, user_id)
);
CREATE INDEX task_project_status_idx ON task(project_id, status);
