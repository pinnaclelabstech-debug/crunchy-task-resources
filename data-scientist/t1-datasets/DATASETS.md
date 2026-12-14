# Data Scientist T1 — your dataset

Pick the file for your variant digit (last digit of your enrolment reference). Every file is a binary classification problem: the last column is the target.

Read the column descriptions carefully, **especially the ones that say when a value is recorded**. That matters for LEAKAGE.md.

## 0 · `0_canteen_meal_plans.csv`

6,411 rows · target `plan_not_renewed` · positive rate about 21%

| Column | Meaning |
|---|---|
| `record_id` | Row ID |
| `record_month` | Month the record was created (YYYY-MM) |
| `months_on_plan` | Months the member has been on a meal plan |
| `meals_taken_last_month` | Meals eaten in the last full month |
| `avg_rating_given` | Average of the member's meal ratings (1-5) |
| `complaints_raised` | Complaints logged in the last 3 months |
| `distance_from_canteen_km` | Distance from the member's hostel or home |
| `age` | Age in years |
| `member_type` | One of: Student, Staff |
| `diet` | One of: Veg, Non-veg |
| `pays_by` | One of: UPI, Cash |
| `refund_requested` | 1 if the member asked for unused meal credits back. Logged by the cashier when the plan period ends. |
| `plan_not_renewed` | TARGET. 1 if the member did not renew their monthly meal plan for the next month |

## 1 · `1_library_issues.csv`

6,700 rows · target `returned_late` · positive rate about 22%

| Column | Meaning |
|---|---|
| `record_id` | Row ID |
| `record_month` | Month the record was created (YYYY-MM) |
| `days_allowed` | Loan period given at issue |
| `book_pages` | Pages in the book |
| `member_age` | Member's age in years |
| `past_late_returns` | Late returns by this member in the previous 12 months |
| `books_issued_together` | Books issued in the same visit |
| `distance_km` | Member's distance from the branch |
| `member_type` | One of: Student, Faculty, Public |
| `genre` | One of: Fiction, Exam prep, Reference, Comics, Non-fiction |
| `issued_in_exam_season` | One of: Yes, No |
| `late_fee_collected` | Late fee collected for this issue, in rupees. Entered at the counter when the book is returned. |
| `returned_late` | TARGET. 1 if the book came back after its due date |

## 2 · `2_gym_members.csv`

5,472 rows · target `churned_within_90_days` · positive rate about 24%

| Column | Meaning |
|---|---|
| `record_id` | Row ID |
| `record_month` | Month the record was created (YYYY-MM) |
| `age` | Age at joining |
| `visits_first_month` | Check-ins in the first 30 days |
| `distance_km` | Distance from home to gym |
| `fee_paid` | Fee paid at joining (rupees) |
| `classes_booked_first_month` | Group classes booked in the first 30 days |
| `signup_discount_pct` | Discount given at sign-up |
| `plan` | One of: Monthly, Quarterly, Annual |
| `trainer_assigned` | One of: Yes, No |
| `joined_with_friend` | One of: Yes, No |
| `exit_survey_completed` | 1 if the member filled in the exit survey. The survey link is sent when a membership lapses. |
| `churned_within_90_days` | TARGET. 1 if the member stopped coming and did not renew within 90 days of joining |

## 3 · `3_lab_appointments.csv`

5,537 rows · target `missed_appointment` · positive rate about 25%

| Column | Meaning |
|---|---|
| `record_id` | Row ID |
| `record_month` | Month the record was created (YYYY-MM) |
| `lead_time_days` | Days between booking and the appointment |
| `patient_age` | Patient age in years |
| `previous_no_shows` | Earlier missed appointments by this patient |
| `distance_km` | Distance from the lab or collection hub |
| `tests_booked` | Tests in the booking |
| `amount` | Booking value in rupees |
| `collection` | One of: Walk-in, Home collection |
| `sms_reminder_sent` | One of: Yes, No |
| `booking_channel` | One of: App, Phone, Doctor referral |
| `slot` | One of: Morning, Afternoon |
| `rebooking_link_sent` | 1 if the front desk sent a rebooking link. Sent the evening after a booking that did not go ahead. |
| `missed_appointment` | TARGET. 1 if the patient did not turn up (or was not home) for the booked sample collection |

## 4 · `4_tuition_students.csv`

5,403 rows · target `dropped_out` · positive rate about 26%

| Column | Meaning |
|---|---|
| `record_id` | Row ID |
| `record_month` | Month the record was created (YYYY-MM) |
| `attendance_first_month_pct` | Attendance in the first month (%) |
| `first_test_score` | Score in the first monthly test (%) |
| `fee_delay_days` | Days the first monthly fee was late |
| `distance_km` | Distance from home |
| `batch_size` | Students in the batch |
| `doubt_sessions_attended` | Doubt-clearing sessions attended in month one |
| `class_level` | One of: Class 9, Class 10, Class 11, Class 12 |
| `subject_batch` | One of: Maths, Science, Commerce, English |
| `sibling_enrolled` | One of: Yes, No |
| `scholarship` | One of: Yes, No |
| `admission_fee_refunded` | 1 if any part of the admission fee was refunded. Processed by the accounts desk on withdrawal. |
| `dropped_out` | TARGET. 1 if the student left before the end of the academic term |

## 5 · `5_bike_rentals.csv`

5,458 rows · target `returned_damaged` · positive rate about 27%

| Column | Meaning |
|---|---|
| `record_id` | Row ID |
| `record_month` | Month the record was created (YYYY-MM) |
| `hours_booked` | Rental length booked, in hours |
| `rider_age` | Rider's age |
| `licence_years` | Years since the rider got a licence |
| `previous_rentals` | Earlier rentals by this customer |
| `planned_km` | Distance the customer said they would ride |
| `vehicle_age_years` | Age of the vehicle |
| `vehicle` | One of: Scooter, Bike, E-scooter |
| `trip_type` | One of: City, Highway, Hill |
| `weekend` | One of: Yes, No |
| `helmet_rented` | One of: Yes, No |
| `repair_invoice_raised` | 1 if the workshop raised a repair invoice against this rental. Raised after the vehicle is inspected on return. |
| `returned_damaged` | TARGET. 1 if the vehicle came back with damage that needed repair |

## 6 · `6_print_orders.csv`

5,902 rows · target `order_complaint` · positive rate about 29%

| Column | Meaning |
|---|---|
| `record_id` | Row ID |
| `record_month` | Month the record was created (YYYY-MM) |
| `pages` | Pages in the order |
| `shop_orders_that_day` | Orders the shop took that day |
| `promised_hours` | Hours promised for pickup |
| `staff_on_shift` | Staff working the shift |
| `file_pages_mismatch` | Pages in the file minus pages the customer asked for |
| `order_value` | Order value in rupees |
| `job_type` | One of: B&W, Colour, Binding, Lamination, Bulk order |
| `file_format` | One of: PDF, DOCX, Image, Pen drive (mixed) |
| `rush_order` | One of: Yes, No |
| `customer_type` | One of: Student, Office, Walk-in |
| `reprint_done` | 1 if the order was reprinted free of charge. Logged when the reprint is handed over. |
| `order_complaint` | TARGET. 1 if the customer complained about the order (quality, mistake or delay) |

## 7 · `7_tiffin_subscriptions.csv`

6,015 rows · target `cancelled_next_month` · positive rate about 29%

| Column | Meaning |
|---|---|
| `record_id` | Row ID |
| `record_month` | Month the record was created (YYYY-MM) |
| `late_deliveries_last_month` | Deliveries more than 20 minutes late last month |
| `avg_rating` | Average meal rating last month |
| `months_subscribed` | Months as a subscriber |
| `distance_km` | Distance from the kitchen |
| `meals_skipped_last_month` | Meals the customer paused last month |
| `monthly_bill` | Last month's bill in rupees |
| `plan` | One of: Veg lunch, Non-veg lunch, Dinner, Lunch + dinner |
| `customer_type` | One of: Student, Working professional, Family |
| `price_rise_notified` | One of: Yes, No |
| `cancellation_reason_given` | 1 if the customer filled the cancellation-reason form. The form opens when they press Cancel in the app. |
| `cancelled_next_month` | TARGET. 1 if the customer cancelled their subscription for the next month |

## 8 · `8_coworking_members.csv`

6,744 rows · target `member_left` · positive rate about 30%

| Column | Meaning |
|---|---|
| `record_id` | Row ID |
| `record_month` | Month the record was created (YYYY-MM) |
| `months_member` | Months as a member |
| `avg_days_per_week` | Average days a week the member checked in |
| `meeting_room_hours` | Meeting room hours booked last month |
| `team_size` | People on the membership |
| `noise_complaints` | Noise complaints the member raised |
| `monthly_bill` | Monthly bill in rupees |
| `space` | One of: Hot desk, Dedicated desk, Cabin |
| `member_type` | One of: Freelancer, Startup, Corporate |
| `contract` | One of: Monthly, Annual |
| `deposit_refunded` | 1 if the security deposit was refunded. Processed by accounts in the week a membership ends. |
| `member_left` | TARGET. 1 if the member did not renew at the end of their term |

## 9 · `9_repair_jobs.csv`

5,553 rows · target `came_back_within_30_days` · positive rate about 31%

| Column | Meaning |
|---|---|
| `record_id` | Row ID |
| `record_month` | Month the record was created (YYYY-MM) |
| `technician_experience_years` | Experience of the technician who did the job |
| `estimate` | Estimate given at intake, rupees |
| `turnaround_days` | Days from intake to delivery |
| `device_age_years` | Age of the device |
| `previous_repairs` | Earlier repairs on this device at our workshop |
| `parts_replaced` | Parts replaced in this job |
| `item` | One of: Phone, Laptop, TV, Fridge, Washing machine |
| `fault` | One of: Screen, Battery, Board, Other |
| `parts_quality` | One of: Original, Compatible |
| `express_service` | One of: Yes, No |
| `warranty_claim_opened` | 1 if a warranty claim was opened for this job. Opened at the counter when a customer brings a repaired device back. |
| `came_back_within_30_days` | TARGET. 1 if the same device came back with the same fault within 30 days |

