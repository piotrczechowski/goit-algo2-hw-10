class Teacher:
    def __init__(self, first_name, last_name, age, email, can_teach_subjects):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.email = email
        self.can_teach_subjects = can_teach_subjects
        self.assigned_subjects = set()

def create_schedule(subjects, teachers):
    uncovered_subjects = set(subjects)
    schedule = []
    
    while uncovered_subjects:
        best_teacher = None
        best_coverage = 0
        
        for teacher in teachers:
            if teacher in schedule:
                continue
            
            coverage = len(teacher.can_teach_subjects.intersection(uncovered_subjects))
            
            if coverage > best_coverage:
                best_teacher = teacher
                best_coverage = coverage
            elif coverage == best_coverage and best_teacher:
           
                if teacher.age < best_teacher.age:
                    best_teacher = teacher
                    best_coverage = coverage
        
        if not best_teacher or best_coverage == 0:
            return None  
        
       
        subjects_to_assign = best_teacher.can_teach_subjects.intersection(uncovered_subjects)
        best_teacher.assigned_subjects = subjects_to_assign
        schedule.append(best_teacher)
        uncovered_subjects -= subjects_to_assign
    
    return schedule

if __name__ == '__main__':
  
    subjects = {'Mathematics', 'Physics', 'Chemistry', 'Informatics', 'Biology'}
    
    
    teachers = [
        Teacher("Katarzyna", "Nowak", 28, "k.nowak@gmail.com", {'Mathematics', 'Psyhology'}),
        Teacher("Maria", "Kowalska", 48, "maria.kowalska@wp.pl", {'Chemistry'}),
        Teacher("Katarzyna", "Gregory", 50, "k.gregory@ont.pl", {'Informatics', 'Mathematics'}),
        Teacher("Marta", "Iksinska", 29, "m.iksinska@example.com", {'Biology', 'Chemistry'}),
        Teacher("Robert", "Deniro", 32, "r.deniro@outlok.com", {'Physics', 'Informatics'}),
        Teacher("Sylvester", "Stalone", 72, "s.stalonet@interia.com", {'Biology'})
    ]
    
 
    schedule = create_schedule(subjects, teachers)
    
  
    if schedule:
        print("Class Schedule:")
        for teacher in schedule:
            print(f"{teacher.first_name} {teacher.last_name}, {teacher.age} years old, email: {teacher.email}")
            print(f"   Teaches subjects: {', '.join(teacher.assigned_subjects)}\n")
    else:
        print("It is impossible to cover all subjects with the available teachers.")