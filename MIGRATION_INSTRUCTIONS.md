# Events & Rules Supabase Migration Instructions

## ✅ Completed Changes

### 1. Code Refactoring
- ✅ Created `EventsData` class with Supabase integration
- ✅ Created `RulesData` class with Supabase integration
- ✅ Refactored `EventsPage` to use `EventsData`
- ✅ Refactored `RulesPage` to use `RulesData`
- ✅ Updated `main()` to load both data caches
- ✅ Flutter analyzer passed with 0 issues

### 2. Database Schema
Created 3 new Supabase tables:
- `events` - College events with registration support
- `event_registrations` - Junction table for many-to-many relationship
- `rules` - College rules organized by category

---

## 🚀 Steps to Complete Migration

### Step 1: Run SQL in Supabase Dashboard

1. Go to your Supabase project dashboard: https://supabase.com/dashboard
2. Navigate to **SQL Editor**
3. Copy and paste the following SQL commands:

```sql
-- =============================================
-- EVENTS TABLE
-- =============================================
CREATE TABLE IF NOT EXISTS public.events (
  id BIGSERIAL PRIMARY KEY,
  title TEXT NOT NULL,
  description TEXT NOT NULL,
  date TIMESTAMPTZ NOT NULL,
  location TEXT NOT NULL,
  category TEXT NOT NULL,
  image TEXT,
  organizer TEXT NOT NULL,
  registration_required BOOLEAN DEFAULT FALSE,
  max_participants INTEGER,
  created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Enable Row Level Security
ALTER TABLE public.events ENABLE ROW LEVEL SECURITY;

-- Create permissive policy for development (REPLACE WITH PROPER POLICIES IN PRODUCTION)
CREATE POLICY "Allow all operations on events for development"
  ON public.events
  FOR ALL
  USING (true)
  WITH CHECK (true);

-- =============================================
-- EVENT REGISTRATIONS TABLE (Junction Table)
-- =============================================
CREATE TABLE IF NOT EXISTS public.event_registrations (
  id BIGSERIAL PRIMARY KEY,
  event_id BIGINT NOT NULL REFERENCES public.events(id) ON DELETE CASCADE,
  user_email TEXT NOT NULL,
  registered_at TIMESTAMPTZ DEFAULT NOW(),
  UNIQUE(event_id, user_email)  -- Prevent duplicate registrations
);

-- Enable Row Level Security
ALTER TABLE public.event_registrations ENABLE ROW LEVEL SECURITY;

-- Create permissive policy for development
CREATE POLICY "Allow all operations on event_registrations for development"
  ON public.event_registrations
  FOR ALL
  USING (true)
  WITH CHECK (true);

-- =============================================
-- RULES TABLE
-- =============================================
CREATE TABLE IF NOT EXISTS public.rules (
  id BIGSERIAL PRIMARY KEY,
  category TEXT NOT NULL,
  rule_text TEXT NOT NULL,
  order_index INTEGER NOT NULL,
  created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Enable Row Level Security
ALTER TABLE public.rules ENABLE ROW LEVEL SECURITY;

-- Create permissive policy for development
CREATE POLICY "Allow all operations on rules for development"
  ON public.rules
  FOR ALL
  USING (true)
  WITH CHECK (true);

-- =============================================
-- SAMPLE DATA - EVENTS
-- =============================================
INSERT INTO public.events (title, description, date, location, category, image, organizer, registration_required, max_participants)
VALUES
  (
    'Tech Fest 2024',
    'Annual technical festival featuring coding competitions, hackathons, and tech talks',
    '2024-03-15 09:00:00+00',
    'Main Auditorium',
    'Technical',
    'https://images.unsplash.com/photo-1540575467063-178a50c2df87',
    'Computer Science Department',
    true,
    500
  ),
  (
    'Cultural Night',
    'Evening of music, dance, and cultural performances by students',
    '2024-03-20 18:00:00+00',
    'Open Air Theatre',
    'Cultural',
    'https://images.unsplash.com/photo-1533174072545-7a4b6ad7a6c3',
    'Cultural Committee',
    false,
    NULL
  ),
  (
    'Career Guidance Workshop',
    'Industry experts sharing insights on career paths and opportunities',
    '2024-03-25 10:00:00+00',
    'Seminar Hall',
    'Workshop',
    'https://images.unsplash.com/photo-1557804506-669a67965ba0',
    'Training & Placement Cell',
    true,
    100
  ),
  (
    'Annual Sports Day',
    'Inter-department sports competitions including cricket, football, athletics',
    '2024-04-01 07:00:00+00',
    'Sports Ground',
    'Sports',
    'https://images.unsplash.com/photo-1461896836934-ffe607ba8211',
    'Physical Education Department',
    true,
    200
  ),
  (
    'Innovation Hackathon',
    '24-hour hackathon to build innovative solutions for real-world problems',
    '2024-04-10 08:00:00+00',
    'Computer Lab',
    'Technical',
    'https://images.unsplash.com/photo-1504384308090-c894fdcc538d',
    'Innovation Club',
    true,
    50
  );

-- =============================================
-- SAMPLE DATA - RULES
-- =============================================
INSERT INTO public.rules (category, rule_text, order_index)
VALUES
  -- Academic Rules
  ('Academic', 'Minimum 75% attendance required in all subjects', 1),
  ('Academic', 'Plagiarism in assignments will result in disciplinary action', 2),
  ('Academic', 'Use of mobile phones is prohibited during lectures', 3),
  ('Academic', 'Submit assignments before the deadline', 4),
  
  -- Library Rules
  ('Library', 'Maintain complete silence in the library premises', 1),
  ('Library', 'Return borrowed books within 15 days', 2),
  ('Library', 'Maximum 3 books can be issued at a time', 3),
  ('Library', 'Lost or damaged books must be replaced or paid for', 4),
  
  -- Hostel Rules
  ('Hostel', 'Students must return to hostel by 9:00 PM', 1),
  ('Hostel', 'Visitors are not allowed in rooms', 2),
  ('Hostel', 'Lights out at 11:00 PM on weekdays', 3),
  ('Hostel', 'Maintain cleanliness in common areas', 4),
  
  -- General Rules
  ('General', 'Carry ID card at all times within campus', 1),
  ('General', 'Park vehicles only in designated areas', 2),
  ('General', 'Damage to college property will be penalized', 3),
  ('General', 'Ragging is strictly prohibited', 4);
```

4. Click **Run** to execute the SQL
5. Verify in the **Table Editor** that you now have:
   - `events` table with 5 sample events
   - `event_registrations` table (empty initially)
   - `rules` table with 16 rules across 4 categories

---

### Step 2: Run the Flutter App

Run the app with your Supabase credentials:

```powershell
flutter run -d windows --dart-define-from-file=./supabase.env
```

**Alternative (if Chrome debugging timeout occurs):**
```powershell
# Run on Windows desktop instead
flutter run -d windows --dart-define-from-file=./supabase.env

# Or run on Android emulator
flutter run -d emulator-5554 --dart-define-from-file=./supabase.env
```

> **Note:** If you get Chrome debugger timeout errors, use Windows desktop or Android emulator instead. This is a known Flutter 3.35 issue with Chrome DevTools.

---

### Step 3: Test the Migration

#### Test Events Page
1. Navigate to **Events** tab in the app
2. You should see 5 events loaded from Supabase:
   - Tech Fest 2024
   - Cultural Night
   - Career Guidance Workshop
   - Annual Sports Day
   - Innovation Hackathon
3. Click **Register** on an event that requires registration
4. You should see a success message
5. The button should change to **Registered** and be disabled
6. **Verify in Supabase:**
   - Go to Table Editor → `event_registrations`
   - You should see a new row with your email and the event ID

#### Test Rules Page
1. Navigate to **Rules** tab in the app
2. You should see 4 categories:
   - Academic (4 rules)
   - Library (4 rules)
   - Hostel (4 rules)
   - General (4 rules)
3. Each rule should be displayed as a bullet point under its category

---

## 🔧 Technical Details

### New Data Classes

#### `EventsData`
- `loadCache()` - Fetches all events from Supabase ordered by date
- `loadRegistrations(userEmail)` - Loads user's registered events
- `getUpcomingEvents()` - Returns events after current time
- `registerForEvent(eventId, userEmail)` - Adds registration to DB
- `unregisterFromEvent(eventId, userEmail)` - Removes registration
- `isRegistered(eventId)` - Checks if user is registered
- CRUD: `addEvent()`, `updateEvent()`, `deleteEvent()`

#### `RulesData`
- `loadCache()` - Fetches all rules ordered by category and order_index
- `getRulesByCategory()` - Returns `Map<String, List<CollegeRule>>`
- `getCategories()` - Returns list of unique categories
- CRUD: `addRule()`, `updateRule()`, `deleteRule()`

### Database Schema Features
- ✅ Foreign key constraint on `event_registrations.event_id`
- ✅ Cascade delete (deleting event removes all registrations)
- ✅ Unique constraint prevents duplicate registrations
- ✅ Row Level Security enabled (permissive policies for development)
- ✅ Proper indexing via primary keys

---

## ⚠️ Important Notes

### Security
The current RLS policies are **permissive** (allow all operations) for development purposes. Before deploying to production, replace with proper policies:

```sql
-- Example: Allow users to only see their own registrations
CREATE POLICY "Users can view their own registrations"
  ON public.event_registrations
  FOR SELECT
  USING (auth.uid()::text = user_email);
```

### Data Persistence
- Events and Rules are now fully managed in Supabase
- Changes made via Supabase dashboard will immediately reflect in the app (after cache refresh)
- User registrations persist across app restarts

### Error Handling
- Registration failures show SnackBar with error message
- Network errors are caught and displayed to user
- Duplicate registrations prevented by DB constraint

---

## 🎉 Migration Complete!

You have successfully migrated Events and Rules from hardcoded data to Supabase. The app now supports:
- ✅ Real-time event registration tracking
- ✅ Persistent storage of user registrations
- ✅ Centralized rules management
- ✅ Easy content updates via Supabase dashboard
- ✅ Scalable architecture for future features

For questions or issues, check:
- `lib/main.dart` - EventsData and RulesData classes
- `supabase_schema.sql` - Complete database schema
- Supabase dashboard logs for any SQL errors
