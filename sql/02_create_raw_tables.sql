USE campus_activity;

CREATE TABLE rfid_logs (
    student_id VARCHAR(10),
    entry_time DATETIME,
    exit_time DATETIME,
    location VARCHAR(50)
);

CREATE TABLE library_logs (
    student_id VARCHAR(10),
    checkin_time DATETIME,
    checkout_time DATETIME,
    books_issued INT
);

CREATE TABLE lms_logs (
    student_id VARCHAR(10),
    login_time DATETIME,
    logout_time DATETIME,
    course VARCHAR(50)
);