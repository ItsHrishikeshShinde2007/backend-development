INSERT INTO cars (car_id, name, company, type, manufacturing_year, horsepower)
VALUES
    (1, 'Nissan GT-R R35', 'Nissan', 'JDM', 2007, 473),
    (2, 'Honda NSX', 'Honda', 'JDM', 1990, 270),
    (3, 'Toyota Supra A80 Turbo', 'Toyota', 'JDM', 1993, 320),
    (4, 'Bugatti Chiron Super Sport 300+', 'Bugatti', 'Hypercar', 2021, 1578),
    (5, 'Koenigsegg Jesko Absolut', 'Koenigsegg', 'Hypercar', 2024, 1280),
    (6, 'Koenigsegg Regera', 'Koenigsegg', 'Hypercar', 2016, 1500),
    (7, 'Dodge Challenger Scat Pack', 'Dodge', 'Muscle', 2015, 485),
    (8, 'Chevrolet Camaro SS', 'Chevrolet', 'Muscle', 2016, 455),
    (9, 'Chevrolet Corvette C6 ZR1', 'Chevrolet', 'Muscle', 2009, 638),
    (10, 'Dodge Viper V10', 'Dodge', 'Muscle', 1992, 400),
    (11, 'Ferrari 488 GTB', 'Ferrari', 'Italian', 2015, 660),
    (12, 'Lamborghini Huracan EVO', 'Lamborghini', 'Italian', 2019, 631),
    (13, 'Lamborghini Aventador SVJ', 'Lamborghini', 'Italian', 2018, 759);

INSERT INTO notes (heading, content, created_at, updated_at)
VALUES
    ('Database Management', 'This is a subject that manages all the data within the app', CURRENT_TIMESTAMP, CURRENT_TIMESTAMP),
    ('IC engines', 'This is a subject that teaches how internal combustion engines works', CURRENT_TIMESTAMP, CURRENT_TIMESTAMP),
    ('Induction studies', 'This is a subject that how the air gets inside the engine for better performance', CURRENT_TIMESTAMP, CURRENT_TIMESTAMP),
    ('Superchargers', 'This is a subject that explains how the Superchargers work in a engine', CURRENT_TIMESTAMP, CURRENT_TIMESTAMP),
    ('Turbochargers', 'This is a subject that explains how the Turbochargers work in a engine', CURRENT_TIMESTAMP, CURRENT_TIMESTAMP);

INSERT INTO Category (Name, Description)
VALUES
    ('Academics', 'College Subjects and assignments'),
    ('Development', 'Programming and technical projects'),
    ('Personal', 'Personal errands and  responsibilities'),
    ('Content Creation', 'Content planning and production'),
    ('Fitness', 'Exercise and health-related Goals');

INSERT INTO Task (title, description, priority, status, due_date, category_id)
VALUES
    ('Complete AI assignment', 'Finish the Python programming assignment due tomorrow', 'High', 'Pending', '2026-12-08 23:59:00', 1),
    ('Revise DSIP Module 2', 'Read through understand and take notes for the module', 'Medium', 'In Progress', '2026-12-05 23:59:00', 1),
    ('Build Taskmanager API', 'Develop the REST API for the task manager application', 'High', 'In Progress', '2026-12-12 23:59:00', 2),
    ('Review Fast API documentation', 'Read through the Fast API documentation and try executing some examples', 'Low', 'Pending', NULL, 2),
    ('Organizing workspace', 'Keep the workspace clean and organized', 'Low', 'Completed', '2026-12-03 18:00:00', 3),
    ('Plan weekly schedule', 'Create a schedule for the upcoming week', 'Medium', 'Pending', '2026-12-10 20:00:00', 3),
    ('Draft introductory reel', 'Create a short introduction video for the channel', 'Low', 'Pending', '2026-12-15 23:59:00', 4),
    ('Edit Project footage', 'Gather all the clips and make a video', 'High', 'In Progress', '2026-12-06 23:59:00', 4),
    ('Complete strength workout', 'Do the weekly strength training session', 'Medium', 'Completed', NULL, 5),
    ('Plan weekly workout', 'Create a schedule for the upcoming workout sessions', 'Low', 'In Progress', '2026-12-09 19:00:00', 5);