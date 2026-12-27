# PR Annotation: 3236959707

## 📊 PR Metadata

- **PR ID:** 3236959707
- **PR Number:** #647
- **Agent:** Devin
- **Task Type:** Feature
- **GitHub URL:** https://github.com/antiwork/gumroad/pull/647

## 📈 Code Change Statistics

- **Files Changed:** 21
  - Source files: 13
  - Test files: 7
  - Doc files: 0
  - Config files: 1
- **Lines:** +1185 / -680 (total churn: 1865)
- **File types:** .rb:14|.tsx:3|.erb:2|.ts:2

---

## 📝 PR Title

```
Add admin page for sales reports with custom date ranges
```

## 📄 PR Description (Body)

```
# Add sales reports admin page with class renaming

## Summary

This PR adds a new admin page for generating sales reports with custom date ranges and implements a comprehensive renaming of related classes:

- **Class renaming**: `Admin::QuarterlySalesReportsController` → `Admin::SalesReportsController` and `GenerateQuarterlySalesReportJob` → `GenerateSalesReportJob`
- **New admin page**: React-based form with country dropdown, date pickers, and job history display
- **Job management**: Redis-based job tracking with last 20 jobs history and download links
- **Form validation**: Client-side and server-side validation with proper error handling
- **Specs updated**: Removed private method testing and updated to match current code structure

## Review & Testing Checklist for Human

- [ ] **End-to-end testing**: Navigate to `/admin/sales_reports` and test complete workflow (select country, set dates, submit form, verify job appears in history)
- [ ] **Class renaming verification**: Search codebase for any remaining references to old class names (`QuarterlySalesReportsController`, `GenerateQuarterlySalesReportJob`, `quarterly_sales_report`)
- [ ] **Form validation**: Test invalid inputs (future dates, invalid country, empty fields) and verify error messages display correctly
- [ ] **Job completion flow**: Enqueue a job and verify it eventually shows as "completed" with working download link
- [ ] **React component functionality**: Verify form submission updates job history without page refresh and shows success alerts

---

### Diagram

```mermaid
%%{ init : { "theme" : "default" }}%%
graph TD
    Routes["config/routes/admin.rb"]:::minor-edit
    Controller["app/controllers/admin/<br/>sales_reports_controller.rb"]:::major-edit
    Job["app/sidekiq/<br/>generate_sales_report_job.rb"]:::major-edit
    React["app/javascript/components/<br/>server-components/Admin/<br/>SalesReportsPage.tsx"]:::major-edit
    View["app/views/admin/<br/>sales_reports/index.html.erb"]:::minor-edit
    RedisKey["app/services/redis_key.rb"]:::minor-edit
    ControllerSpec["spec/controllers/admin/<br/>sales_reports_controller_spec.rb"]:::major-edit
    RequestSpec["spec/requests/admin/<br/>sales_reports_spec.rb"]:::minor-edit
    JobSpec["spec/sidekiq/<br/>generate_sales_report_job_spec.rb"]:::major-edit

    Routes -->|"admin_sales_reports_path"| Controller
    Controller -->|"enqueues"| Job
    Controller -->|"renders"| React
    React -->|"displays in"| View
    Job -->|"updates status in"| RedisKey
    Controller -->|"stores job history in"| RedisKey

    subgraph Legend
        L1[Major Edit]:::major-edit
        L2[Minor Edit]:::minor-edit
        L3[Context/No Edit]:::context
    end

    classDef major-edit fill:#90EE90
    classDef minor-edit fill:#87CEEB
    classDef context fill:#FFFFFF
```

### Notes

- **Testing limitation**: Local specs couldn't be run due to database connection issues (`gumroad_test` database not found)
- **CI status**: Current CI failures appear to be Docker infrastructure issues (missing `/docker-entrypoint.sh`) rather than code-related problems
- **Redis keys**: Updated from `quarterly_sales_report_jobs` to `sales_report_jobs` for consistency
- **Form parameters**: Changed from `quarterly_sales_report[...]` to `sales_report[...]`
- **Country handling**: Dropdown shows full country names but submits alpha2 codes (e.g., "United Kingdom" → "GB")

**Link to Devin run**: https://app.devin.ai/sessions/c884b07e33314270ae55e24b07770d0d  
**Requested by**: Ershad Kunnakkadan (hello@ershadk.com)
```

---

## 📁 Files Changed

app/controllers/admin/quarterly_sales_reports_controller.rb|app/services/redis_key.rb|app/sidekiq/generate_quarterly_sales_report_job.rb|app/views/admin/quarterly_sales_reports/index.html.erb|config/routes/admin.rb|spec/sidekiq/generate_quarterly_sales_report_job_spec.rb|app/sidekiq/generate_financial_reports_for_previous_quarter_job.rb|spec/sidekiq/generate_financial_reports_for_previous_quarter_job_spec.rb|app/javascript/components/server-components/Admin/Nav.tsx|spec/controllers/admin/quarterly_sales_reports_controller_spec.rb|spec/requests/admin/quarterly_sales_reports_spec.rb|app/javascript/components/server-components/Admin/QuarterlySalesReportsPage.tsx|app/javascript/packs/admin.ts|app/javascript/ssr.ts|app/controllers/admin/sales_reports_controller.rb|app/javascript/components/server-components/Admin/SalesReportsPage.tsx|app/sidekiq/generate_sales_report_job.rb|app/views/admin/sales_reports/index.html.erb|spec/controllers/admin/sales_reports_controller_spec.rb|spec/requests/admin/sales_reports_spec.rb|spec/sidekiq/generate_sales_report_job_spec.rb

---

## 🔧 Code Patches (Full Diffs)

@@ -0,0 +1,57 @@
+# frozen_string_literal: true
+
+class Admin::QuarterlySalesReportsController < Admin::BaseController
+  def index
+    @title = "Quarterly sales reports"
+    @countries = [
+      ["GB", "United Kingdom"],
+      ["AU", "Australia"], 
+      ["SG", "Singapore"],
+      ["NO", "Norway"]
+    ]
+    @job_history = fetch_job_history
+  end
+
+  def create
+    country_code = params[:quarterly_sales_report][:country_code]
+    start_date = Date.parse(params[:quarterly_sales_report][:start_date])
+    end_date = Date.parse(params[:quarterly_sales_report][:end_date])
+    
+    job_id = GenerateQuarterlySalesReportJob.perform_async(
+      country_code, 
+      nil,
+      nil,
+      true,
+      nil,
+      start_date,
+      end_date
+    )
+    
+    store_job_details(job_id, country_code, start_date, end_date)
+    
+    redirect_to admin_quarterly_sales_reports_path, notice: "Quarterly sales report job enqueued successfully!"
+  end
+
+  private
+
+  def fetch_job_history
+    job_data = $redis.lrange(RedisKey.quarterly_sales_report_jobs, 0, 19)
+    job_data.map { |data| JSON.parse(data) }
+  rescue JSON::ParserError
+    []
+  end
+
+  def store_job_details(job_id, country_code, start_date, end_date)
+    job_details = {
+      job_id: job_id,
+      country_code: country_code,
+      start_date: start_date.to_s,
+      end_date: end_date.to_s,
+      enqueued_at: Time.current.to_s,
+      status: "processing"
+    }
+    
+    $redis.lpush(RedisKey.quarterly_sales_report_jobs, job_details.to_json)
+    $redis.ltrim(RedisKey.quarterly_sales_report_jobs, 0, 19)
+  end
+end
---FILE---
@@ -43,5 +43,6 @@ def ytd_sales_report_emails = "reports:ytd_sales_report_emails"
     def failed_seller_purchases_watch_minutes = "failed_seller_purchases_watch_minutes"
     def max_seller_failed_purchases_price_cents = "max_seller_failed_purchases_price_cents"
     def seller_age_threshold_days = "seller_age_threshold_days"
+    def quarterly_sales_report_jobs = "quarterly_sales_report_jobs"
   end
 end
---FILE---
@@ -4,13 +4,18 @@ class GenerateQuarterlySalesReportJob
   include Sidekiq::Job
   sidekiq_options retry: 1, queue: :default, lock: :until_executed, on_conflict: :replace
 
-  def perform(country_code, quarter, year, send_notification = true, s3_prefix = nil)
+  def perform(country_code, quarter, year, send_notification = true, s3_prefix = nil, start_date = nil, end_date = nil)
     country = ISO3166::Country[country_code].tap { |value| raise ArgumentError, "Invalid country code" unless value }
-    raise ArgumentError, "Invalid quarter" unless quarter.in?(1..4)
-    raise ArgumentError, "Invalid year" unless year.in?(2014..3200)
-
-    start_time_of_quarter = Date.new(year, (1 + 3 * (quarter - 1)).to_i).beginning_of_month.beginning_of_day
-    end_time_of_quarter = Date.new(year, (3 + 3 * (quarter - 1)).to_i).end_of_month.end_of_day
+    
+    if start_date && end_date
+      start_time_of_quarter = Date.parse(start_date.to_s).beginning_of_day
+      end_time_of_quarter = Date.parse(end_date.to_s).end_of_day
+    else
+      raise ArgumentError, "Invalid quarter" unless quarter.in?(1..4)
+      raise ArgumentError, "Invalid year" unless year.in?(2014..3200)
+      start_time_of_quarter = Date.new(year, (1 + 3 * (quarter - 1)).to_i).beginning_of_month.beginning_of_day
+      end_time_of_quarter = Date.new(year, (3 + 3 * (quarter - 1)).to_i).end_of_month.end_of_day
+    end
 
     begin
       temp_file = Tempfile.new
@@ -53,7 +58,13 @@ def perform(country_code, quarter, year, send_notification = true, s3_prefix = n
       s3_signed_url = s3_object.presigned_url(:get, expires_in: 1.week.to_i).to_s
 
       if send_notification
-        SlackMessageWorker.perform_async("payments", slack_sender(country_code), "#{country.common_name} Q#{quarter} #{year} sales report is ready - #{s3_signed_url}", "green")
+        message = if quarter && year
+          "#{country.common_name} Q#{quarter} #{year} sales report is ready - #{s3_signed_url}"
+        else
+          "#{country.common_name} sales report (#{start_time_of_quarter.to_date} to #{end_time_of_quarter.to_date}) is ready - #{s3_signed_url}"
+        end
+        SlackMessageWorker.perform_async("payments", slack_sender(country_code), message, "green")
+        update_job_status_to_completed(country_code, start_time_of_quarter, end_time_of_quarter)
       end
     ensure
       temp_file.close
@@ -85,4 +96,20 @@ def slack_sender(country_code)
         "VAT Reporting"
       end
     end
+
+    def update_job_status_to_completed(country_code, start_time, end_time)
+      job_data = $redis.lrange(RedisKey.quarterly_sales_report_jobs, 0, 19)
+      job_data.each_with_index do |data, index|
+        job = JSON.parse(data)
+        if job["country_code"] == country_code && 
+           job["start_date"] == start_time.to_date.to_s && 
+           job["end_date"] == end_time.to_date.to_s &&
+           job["status"] == "processing"
+          job["status"] = "completed"
+          $redis.lset(RedisKey.quarterly_sales_report_jobs, index, job.to_json)
+          break
+        end
+      end
+    rescue JSON::ParserError
+    end
 end
---FILE---
@@ -0,0 +1,51 @@
+<%= load_pack("admin") %>
+
+<%= form_for :quarterly_sales_report, url: admin_quarterly_sales_reports_path, method: :post do |f| %>
+  <section>
+    <header>
+      Enqueue quarterly sales report jobs with custom date ranges
+    </header>
+
+    <%= f.label "Country" %>
+    <%= f.select :country_code, options_for_select(@countries), { prompt: "Select country" } %>
+
+    <%= f.label "Start date" %>
+    <%= f.text_field :start_date, placeholder: "YYYY-MM-DD", class: "w-full rounded-md" %>
+
+    <%= f.label "End date" %>
+    <%= f.text_field :end_date, placeholder: "YYYY-MM-DD", class: "w-full rounded-md" %>
+
+    <%= button_tag "Enqueue report job", type: :submit, class: "button primary" %>
+  </section>
+<% end %>
+
+<section>
+  <header>
+    Job history (last 20)
+  </header>
+  
+  <% if @job_history.any? %>
+    <table>
+      <thead>
+        <tr>
+          <th>Country</th>
+          <th>Date range</th>
+          <th>Enqueued at</th>
+          <th>Status</th>
+        </tr>
+      </thead>
+      <tbody>
+        <% @job_history.each do |job| %>
+          <tr>
+            <td><%= job["country_code"] %></td>
+            <td><%= job["start_date"] %> to <%= job["end_date"] %></td>
+            <td><%= Time.parse(job["enqueued_at"]).strftime("%Y-%m-%d %H:%M") %></td>
+            <td><%= job["status"] %></td>
+          </tr>
+        <% end %>
+      </tbody>
+    </table>
+  <% else %>
+    <p>No jobs enqueued yet.</p>
+  <% end %>
+</section>
---FILE---
@@ -102,6 +102,8 @@
     end
   end
 
+  resources :quarterly_sales_reports, only: [:index, :create]
+
   resources :merchant_accounts, only: [:show] do
     member do
       get :live_attributes
---FILE---
@@ -5,7 +5,7 @@ def index
     @title = "Quarterly sales reports"
     @countries = [
       ["GB", "United Kingdom"],
-      ["AU", "Australia"], 
+      ["AU", "Australia"],
       ["SG", "Singapore"],
       ["NO", "Norway"]
     ]
@@ -16,42 +16,41 @@ def create
     country_code = params[:quarterly_sales_report][:country_code]
     start_date = Date.parse(params[:quarterly_sales_report][:start_date])
     end_date = Date.parse(params[:quarterly_sales_report][:end_date])
-    
+
     job_id = GenerateQuarterlySalesReportJob.perform_async(
-      country_code, 
+      country_code,
       nil,
       nil,
       true,
       nil,
       start_date,
       end_date
     )
-    
+
     store_job_details(job_id, country_code, start_date, end_date)
-    
+
     redirect_to admin_quarterly_sales_reports_path, notice: "Quarterly sales report job enqueued successfully!"
   end
 
   private
+    def fetch_job_history
+      job_data = $redis.lrange(RedisKey.quarterly_sales_report_jobs, 0, 19)
+      job_data.map { |data| JSON.parse(data) }
+    rescue JSON::ParserError
+      []
+    end
 
-  def fetch_job_history
-    job_data = $redis.lrange(RedisKey.quarterly_sales_report_jobs, 0, 19)
-    job_data.map { |data| JSON.parse(data) }
-  rescue JSON::ParserError
-    []
-  end
+    def store_job_details(job_id, country_code, start_date, end_date)
+      job_details = {
+        job_id: job_id,
+        country_code: country_code,
+        start_date: start_date.to_s,
+        end_date: end_date.to_s,
+        enqueued_at: Time.current.to_s,
+        status: "processing"
+      }
 
-  def store_job_details(job_id, country_code, start_date, end_date)
-    job_details = {
-      job_id: job_id,
-      country_code: country_code,
-      start_date: start_date.to_s,
-      end_date: end_date.to_s,
-      enqueued_at: Time.current.to_s,
-      status: "processing"
-    }
-    
-    $redis.lpush(RedisKey.quarterly_sales_report_jobs, job_details.to_json)
-    $redis.ltrim(RedisKey.quarterly_sales_report_jobs, 0, 19)
-  end
+      $redis.lpush(RedisKey.quarterly_sales_report_jobs, job_details.to_json)
+      $redis.ltrim(RedisKey.quarterly_sales_report_jobs, 0, 19)
+    end
 end
---FILE---
@@ -6,7 +6,7 @@ class GenerateQuarterlySalesReportJob
 
   def perform(country_code, quarter, year, send_notification = true, s3_prefix = nil, start_date = nil, end_date = nil)
     country = ISO3166::Country[country_code].tap { |value| raise ArgumentError, "Invalid country code" unless value }
-    
+
     if start_date && end_date
       start_time_of_quarter = Date.parse(start_date.to_s).beginning_of_day
       end_time_of_quarter = Date.parse(end_date.to_s).end_of_day
@@ -101,8 +101,8 @@ def update_job_status_to_completed(country_code, start_time, end_time)
       job_data = $redis.lrange(RedisKey.quarterly_sales_report_jobs, 0, 19)
       job_data.each_with_index do |data, index|
         job = JSON.parse(data)
-        if job["country_code"] == country_code && 
-           job["start_date"] == start_time.to_date.to_s && 
+        if job["country_code"] == country_code &&
+           job["start_date"] == start_time.to_date.to_s &&
            job["end_date"] == end_time.to_date.to_s &&
            job["status"] == "processing"
           job["status"] = "completed"
---FILE---
@@ -4,18 +4,11 @@ class GenerateQuarterlySalesReportJob
   include Sidekiq::Job
   sidekiq_options retry: 1, queue: :default, lock: :until_executed, on_conflict: :replace
 
-  def perform(country_code, quarter, year, send_notification = true, s3_prefix = nil, start_date = nil, end_date = nil)
+  def perform(country_code, start_date, end_date, send_notification = true, s3_prefix = nil)
     country = ISO3166::Country[country_code].tap { |value| raise ArgumentError, "Invalid country code" unless value }
-
-    if start_date && end_date
-      start_time_of_quarter = Date.parse(start_date.to_s).beginning_of_day
-      end_time_of_quarter = Date.parse(end_date.to_s).end_of_day
-    else
-      raise ArgumentError, "Invalid quarter" unless quarter.in?(1..4)
-      raise ArgumentError, "Invalid year" unless year.in?(2014..3200)
-      start_time_of_quarter = Date.new(year, (1 + 3 * (quarter - 1)).to_i).beginning_of_month.beginning_of_day
-      end_time_of_quarter = Date.new(year, (3 + 3 * (quarter - 1)).to_i).end_of_month.end_of_day
-    end
+    
+    start_time_of_quarter = Date.parse(start_date.to_s).beginning_of_day
+    end_time_of_quarter = Date.parse(end_date.to_s).end_of_day
 
     begin
       temp_file = Tempfile.new
@@ -50,19 +43,15 @@ def perform(country_code, quarter, year, send_notification = true, s3_prefix = n
 
       temp_file.rewind
 
-      s3_filename = "#{country.common_name.downcase}-sales-report-Q#{quarter}-#{year}-#{SecureRandom.hex(4)}.csv"
+      s3_filename = "#{country.common_name.downcase}-sales-report-#{start_time_of_quarter.to_date}-to-#{end_time_of_quarter.to_date}-#{SecureRandom.hex(4)}.csv"
       base_path = "sales-tax/#{country.alpha2.downcase}-sales-quarterly/#{s3_filename}"
       s3_report_key = s3_prefix.present? ? "#{s3_prefix.chomp('/')}/#{base_path}" : base_path
       s3_object = Aws::S3::Resource.new.bucket(REPORTING_S3_BUCKET).object(s3_report_key)
       s3_object.upload_file(temp_file)
       s3_signed_url = s3_object.presigned_url(:get, expires_in: 1.week.to_i).to_s
 
       if send_notification
-        message = if quarter && year
-          "#{country.common_name} Q#{quarter} #{year} sales report is ready - #{s3_signed_url}"
-        else
-          "#{country.common_name} sales report (#{start_time_of_quarter.to_date} to #{end_time_of_quarter.to_date}) is ready - #{s3_signed_url}"
-        end
+        message = "#{country.common_name} sales report (#{start_time_of_quarter.to_date} to #{end_time_of_quarter.to_date}) is ready - #{s3_signed_url}"
         SlackMessageWorker.perform_async("payments", slack_sender(country_code), message, "green")
         update_job_status_to_completed(country_code, start_time_of_quarter, end_time_of_quarter)
       end
---FILE---
@@ -4,19 +4,11 @@
 
 describe GenerateQuarterlySalesReportJob do
   let (:country_code) { "GB" }
-  let(:quarter) { 1 }
-  let (:year) { 2015 }
-
-  it "raises an argument error if the year is out of bounds" do
-    expect { described_class.new.perform(country_code, quarter, 2013) }.to raise_error(ArgumentError)
-  end
-
-  it "raises an argument error if the month is out of bounds" do
-    expect { described_class.new.perform(country_code, 13, year) }.to raise_error(ArgumentError)
-  end
+  let(:start_date) { Date.new(2015, 1, 1) }
+  let (:end_date) { Date.new(2015, 3, 31) }
 
   it "raises an argument error if the country code is not valid" do
-    expect { described_class.new.perform("AUS", quarter, year) }.to raise_error(ArgumentError)
+    expect { described_class.new.perform("AUS", start_date, end_date) }.to raise_error(ArgumentError)
   end
 
   describe "happy case", :vcr do
@@ -51,7 +43,7 @@
     it "creates a CSV file for sales into the United Kingdom" do
       expect(s3_bucket_double).to receive(:object).ordered.and_return(@s3_object)
 
-      described_class.new.perform(country_code, quarter, year)
+      described_class.new.perform(country_code, start_date, end_date)
 
       expect(SlackMessageWorker).to have_enqueued_sidekiq_job("payments", "VAT Reporting", anything, "green")
 
@@ -93,7 +85,7 @@
     it "creates a CSV file for sales into Australia" do
       expect(s3_bucket_double).to receive(:object).ordered.and_return(@s3_object)
 
-      described_class.new.perform("AU", quarter, year)
+      described_class.new.perform("AU", start_date, end_date)
 
       expect(SlackMessageWorker).to have_enqueued_sidekiq_job("payments", "GST Reporting", anything, "green")
 
@@ -123,7 +115,7 @@
     it "creates a CSV file for sales into Singapore" do
       expect(s3_bucket_double).to receive(:object).ordered.and_return(@s3_object)
 
-      described_class.new.perform("SG", quarter, year)
+      described_class.new.perform("SG", start_date, end_date)
 
       expect(SlackMessageWorker).to have_enqueued_sidekiq_job("payments", "GST Reporting", anything, "green")
 
@@ -154,7 +146,7 @@
        vcr: { cassette_name: "GenerateQuarterlySalesReportJob/happy_case/creates_a_CSV_file_for_sales_into_the_United_Kingdom" } do
       expect(s3_bucket_double).to receive(:object).ordered.and_return(@s3_object)
 
-      described_class.new.perform(country_code, quarter, year, false)
+      described_class.new.perform(country_code, start_date, end_date, false)
 
       expect(SlackMessageWorker.jobs.size).to eq(0)
     end
@@ -163,7 +155,7 @@
        vcr: { cassette_name: "GenerateQuarterlySalesReportJob/happy_case/creates_a_CSV_file_for_sales_into_the_United_Kingdom" } do
       expect(s3_bucket_double).to receive(:object).ordered.and_return(@s3_object)
 
-      described_class.new.perform(country_code, quarter, year, true)
+      described_class.new.perform(country_code, start_date, end_date, true)
 
       expect(SlackMessageWorker).to have_enqueued_sidekiq_job("payments", "VAT Reporting", anything, "green")
     end
@@ -172,7 +164,7 @@
        vcr: { cassette_name: "GenerateQuarterlySalesReportJob/happy_case/creates_a_CSV_file_for_sales_into_the_United_Kingdom" } do
       expect(s3_bucket_double).to receive(:object).ordered.and_return(@s3_object)
 
-      described_class.new.perform(country_code, quarter, year)
+      described_class.new.perform(country_code, start_date, end_date)
 
       expect(SlackMessageWorker).to have_enqueued_sidekiq_job("payments", "VAT Reporting", anything, "green")
     end
@@ -203,39 +195,43 @@
       custom_prefix = "custom/reports"
       expect(s3_bucket_double).to receive(:object) do |key|
         expect(key).to start_with("#{custom_prefix}/sales-tax/gb-sales-quarterly/")
+        expect(key).to include("united-kingdom-sales-report-2015-01-01-to-2015-03-31")
         @s3_object
       end
 
-      described_class.new.perform(country_code, quarter, year, true, custom_prefix)
+      described_class.new.perform(country_code, start_date, end_date, true, custom_prefix)
     end
 
     it "handles s3_prefix with trailing slash" do
       custom_prefix = "custom/reports/"
       expect(s3_bucket_double).to receive(:object) do |key|
         expect(key).to start_with("custom/reports/sales-tax/gb-sales-quarterly/")
         expect(key).not_to include("//")
+        expect(key).to include("united-kingdom-sales-report-2015-01-01-to-2015-03-31")
         @s3_object
       end
 
-      described_class.new.perform(country_code, quarter, year, true, custom_prefix)
+      described_class.new.perform(country_code, start_date, end_date, true, custom_prefix)
     end
 
     it "uses default path when s3_prefix is nil" do
       expect(s3_bucket_double).to receive(:object) do |key|
         expect(key).to start_with("sales-tax/gb-sales-quarterly/")
+        expect(key).to include("united-kingdom-sales-report-2015-01-01-to-2015-03-31")
         @s3_object
       end
 
-      described_class.new.perform(country_code, quarter, year, true, nil)
+      described_class.new.perform(country_code, start_date, end_date, true, nil)
     end
 
     it "uses default path when s3_prefix is empty string" do
       expect(s3_bucket_double).to receive(:object) do |key|
         expect(key).to start_with("sales-tax/gb-sales-quarterly/")
+        expect(key).to include("united-kingdom-sales-report-2015-01-01-to-2015-03-31")
         @s3_object
       end
 
-      described_class.new.perform(country_code, quarter, year, true, "")
+      described_class.new.perform(country_code, start_date, end_date, true, "")
     end
   end
 end
---FILE---
@@ -19,12 +19,10 @@ def create
 
     job_id = GenerateQuarterlySalesReportJob.perform_async(
       country_code,
-      nil,
-      nil,
-      true,
-      nil,
       start_date,
-      end_date
+      end_date,
+      true,
+      nil
     )
 
     store_job_details(job_id, country_code, start_date, end_date)
---FILE---
@@ -8,12 +8,13 @@ def perform
     return unless Rails.env.production?
 
     quarter_start_date = Date.current.prev_quarter.beginning_of_quarter
+    quarter_end_date = Date.current.prev_quarter.end_of_quarter
     quarter = ((quarter_start_date.month - 1) / 3) + 1
 
     CreateVatReportJob.perform_async(quarter, quarter_start_date.year)
 
     [Compliance::Countries::GBR, Compliance::Countries::AUS, Compliance::Countries::SGP, Compliance::Countries::NOR].each do |country|
-      GenerateQuarterlySalesReportJob.perform_async(country.alpha2, quarter, quarter_start_date.year)
+      GenerateQuarterlySalesReportJob.perform_async(country.alpha2, quarter_start_date, quarter_end_date)
     end
   end
 end
---FILE---
@@ -6,7 +6,7 @@ class GenerateQuarterlySalesReportJob
 
   def perform(country_code, start_date, end_date, send_notification = true, s3_prefix = nil)
     country = ISO3166::Country[country_code].tap { |value| raise ArgumentError, "Invalid country code" unless value }
-    
+
     start_time_of_quarter = Date.parse(start_date.to_s).beginning_of_day
     end_time_of_quarter = Date.parse(end_date.to_s).end_of_day
 
---FILE---
@@ -14,7 +14,7 @@ def perform
     CreateVatReportJob.perform_async(quarter, quarter_start_date.year)
 
     [Compliance::Countries::GBR, Compliance::Countries::AUS, Compliance::Countries::SGP, Compliance::Countries::NOR].each do |country|
-      GenerateQuarterlySalesReportJob.perform_async(country.alpha2, quarter_start_date, quarter_end_date)
+      GenerateQuarterlySalesReportJob.perform_async(country.alpha2, quarter_start_date.to_s, quarter_end_date.to_s)
     end
   end
 end
---FILE---
@@ -43,7 +43,7 @@ def perform(country_code, start_date, end_date, send_notification = true, s3_pre
 
       temp_file.rewind
 
-      s3_filename = "#{country.common_name.downcase}-sales-report-#{start_time_of_quarter.to_date}-to-#{end_time_of_quarter.to_date}-#{SecureRandom.hex(4)}.csv"
+      s3_filename = "#{country.common_name.downcase.gsub(' ', '-')}-sales-report-#{start_time_of_quarter.to_date}-to-#{end_time_of_quarter.to_date}-#{SecureRandom.hex(4)}.csv"
       base_path = "sales-tax/#{country.alpha2.downcase}-sales-quarterly/#{s3_filename}"
       s3_report_key = s3_prefix.present? ? "#{s3_prefix.chomp('/')}/#{base_path}" : base_path
       s3_object = Aws::S3::Resource.new.bucket(REPORTING_S3_BUCKET).object(s3_report_key)
---FILE---
@@ -43,7 +43,7 @@ def perform(country_code, start_date, end_date, send_notification = true, s3_pre
 
       temp_file.rewind
 
-      s3_filename = "#{country.common_name.downcase.gsub(' ', '-')}-sales-report-#{start_time_of_quarter.to_date}-to-#{end_time_of_quarter.to_date}-#{SecureRandom.hex(4)}.csv"
+      s3_filename = "#{country.common_name.downcase.tr(' ', '-')}-sales-report-#{start_time_of_quarter.to_date}-to-#{end_time_of_quarter.to_date}-#{SecureRandom.hex(4)}.csv"
       base_path = "sales-tax/#{country.alpha2.downcase}-sales-quarterly/#{s3_filename}"
       s3_report_key = s3_prefix.present? ? "#{s3_prefix.chomp('/')}/#{base_path}" : base_path
       s3_object = Aws::S3::Resource.new.bucket(REPORTING_S3_BUCKET).object(s3_report_key)
---FILE---
@@ -18,10 +18,10 @@
 
       expect(CreateVatReportJob).to have_enqueued_sidekiq_job(an_instance_of(Integer), an_instance_of(Integer))
 
-      expect(GenerateQuarterlySalesReportJob).to have_enqueued_sidekiq_job("GB", an_instance_of(Integer), an_instance_of(Integer))
-      expect(GenerateQuarterlySalesReportJob).to have_enqueued_sidekiq_job("AU", an_instance_of(Integer), an_instance_of(Integer))
-      expect(GenerateQuarterlySalesReportJob).to have_enqueued_sidekiq_job("SG", an_instance_of(Integer), an_instance_of(Integer))
-      expect(GenerateQuarterlySalesReportJob).to have_enqueued_sidekiq_job("NO", an_instance_of(Integer), an_instance_of(Integer))
+      expect(GenerateQuarterlySalesReportJob).to have_enqueued_sidekiq_job("GB", an_instance_of(String), an_instance_of(String))
+      expect(GenerateQuarterlySalesReportJob).to have_enqueued_sidekiq_job("AU", an_instance_of(String), an_instance_of(String))
+      expect(GenerateQuarterlySalesReportJob).to have_enqueued_sidekiq_job("SG", an_instance_of(String), an_instance_of(String))
+      expect(GenerateQuarterlySalesReportJob).to have_enqueued_sidekiq_job("NO", an_instance_of(String), an_instance_of(String))
     end
 
     [[2017,  1, 2016, 4],
---FILE---
@@ -2,13 +2,8 @@
 
 class Admin::QuarterlySalesReportsController < Admin::BaseController
   def index
-    @title = "Quarterly sales reports"
-    @countries = [
-      ["GB", "United Kingdom"],
-      ["AU", "Australia"],
-      ["SG", "Singapore"],
-      ["NO", "Norway"]
-    ]
+    @title = "Sales reports"
+    @countries = Compliance::Countries.for_select
     @job_history = fetch_job_history
   end
 
@@ -27,7 +22,7 @@ def create
 
     store_job_details(job_id, country_code, start_date, end_date)
 
-    redirect_to admin_quarterly_sales_reports_path, notice: "Quarterly sales report job enqueued successfully!"
+    redirect_to admin_quarterly_sales_reports_path, notice: "Sales report job enqueued successfully!"
   end
 
   private
---FILE---
@@ -65,6 +65,7 @@ export const Nav = ({ title, current_user }: Props) => {
         <NavLink text="Sidekiq" icon="lighting-fill" href={Routes.admin_sidekiq_web_url(routeParams)} />
         <NavLink text="Features" icon="solid-flag" href={Routes.admin_flipper_ui_url(routeParams)} />
         <NavLink text="Refund queue" icon="solid-currency-dollar" href={Routes.admin_refund_queue_url(routeParams)} />
+        <NavLink text="Sales reports" icon="bar-chart-fill" href={Routes.admin_quarterly_sales_reports_url(routeParams)} />
       </section>
     </NavFramework>
   );
---FILE---
@@ -3,7 +3,7 @@
 <%= form_for :quarterly_sales_report, url: admin_quarterly_sales_reports_path, method: :post do |f| %>
   <section>
     <header>
-      Enqueue quarterly sales report jobs with custom date ranges
+      Enqueue sales report jobs with custom date ranges
     </header>
 
     <%= f.label "Country" %>
---FILE---
@@ -3,7 +3,7 @@
 class Admin::QuarterlySalesReportsController < Admin::BaseController
   def index
     @title = "Sales reports"
-    @countries = Compliance::Countries.for_select
+    @countries = Compliance::Countries.for_select.map { |alpha2, name| [name, alpha2] }
     @job_history = fetch_job_history
   end
 
---FILE---
@@ -0,0 +1,133 @@
+# frozen_string_literal: true
+
+require "spec_helper"
+require "shared_examples/admin_base_controller_concern"
+
+describe Admin::QuarterlySalesReportsController do
+  render_views
+
+  it_behaves_like "inherits from Admin::BaseController"
+
+  let(:admin_user) { create(:admin_user) }
+  before(:each) do
+    sign_in admin_user
+  end
+
+  describe "GET index" do
+    it "renders the page" do
+      get :index
+
+      expect(response).to be_successful
+      expect(response).to render_template(:index)
+    end
+
+    it "sets the page title" do
+      get :index
+
+      expect(assigns(:title)).to eq("Sales reports")
+    end
+
+    it "loads countries for dropdown" do
+      get :index
+
+      expect(assigns(:countries)).to be_present
+      expect(assigns(:countries).first).to be_an(Array)
+      expect(assigns(:countries).first.size).to eq(2)
+    end
+
+    it "loads job history from Redis" do
+      allow($redis).to receive(:lrange).with(RedisKey.quarterly_sales_report_jobs, 0, 19).and_return(['{"job_id":"123","status":"processing"}'])
+      
+      get :index
+
+      expect(assigns(:job_history)).to be_present
+      expect(assigns(:job_history).first["job_id"]).to eq("123")
+    end
+  end
+
+  describe "POST create" do
+    let(:country_code) { "GB" }
+    let(:start_date) { "2023-01-01" }
+    let(:end_date) { "2023-03-31" }
+    let(:params) do
+      {
+        quarterly_sales_report: {
+          country_code: country_code,
+          start_date: start_date,
+          end_date: end_date
+        }
+      }
+    end
+
+    before do
+      allow($redis).to receive(:lpush)
+      allow($redis).to receive(:ltrim)
+    end
+
+    it "enqueues a GenerateQuarterlySalesReportJob" do
+      post :create, params: params
+
+      expect(GenerateQuarterlySalesReportJob).to have_enqueued_sidekiq_job(
+        country_code,
+        Date.parse(start_date),
+        Date.parse(end_date),
+        true,
+        nil
+      )
+    end
+
+    it "stores job details in Redis" do
+      expect($redis).to receive(:lpush).with(RedisKey.quarterly_sales_report_jobs, anything)
+      expect($redis).to receive(:ltrim).with(RedisKey.quarterly_sales_report_jobs, 0, 19)
+
+      post :create, params: params
+    end
+
+    it "redirects with success notice" do
+      post :create, params: params
+
+      expect(response).to redirect_to(admin_quarterly_sales_reports_path)
+      expect(flash[:notice]).to eq("Sales report job enqueued successfully!")
+    end
+
+    it "parses dates correctly" do
+      allow(GenerateQuarterlySalesReportJob).to receive(:perform_async).and_return("job_id_123")
+
+      post :create, params: params
+
+      expect(GenerateQuarterlySalesReportJob).to have_received(:perform_async).with(
+        country_code,
+        Date.new(2023, 1, 1),
+        Date.new(2023, 3, 31),
+        true,
+        nil
+      )
+    end
+  end
+
+  describe "private methods" do
+    describe "#fetch_job_history" do
+      it "returns parsed job data from Redis" do
+        job_data = ['{"job_id":"123","status":"processing"}', '{"job_id":"456","status":"completed"}']
+        allow($redis).to receive(:lrange).with(RedisKey.quarterly_sales_report_jobs, 0, 19).and_return(job_data)
+
+        controller = described_class.new
+        result = controller.send(:fetch_job_history)
+
+        expect(result).to eq([
+          {"job_id" => "123", "status" => "processing"},
+          {"job_id" => "456", "status" => "completed"}
+        ])
+      end
+
+      it "returns empty array on JSON parse error" do
+        allow($redis).to receive(:lrange).with(RedisKey.quarterly_sales_report_jobs, 0, 19).and_return(['invalid json'])
+
+        controller = described_class.new
+        result = controller.send(:fetch_job_history)
+
+        expect(result).to eq([])
+      end
+    end
+  end
+end
---FILE---
@@ -0,0 +1,116 @@
+# frozen_string_literal: true
+
+require "spec_helper"
+
+describe "Admin::QuarterlySalesReportsController", type: :feature, js: true do
+  let(:admin) { create(:admin_user) }
+
+  before do
+    login_as(admin)
+  end
+
+  describe "GET /admin/quarterly_sales_reports" do
+    it "displays the sales reports page" do
+      visit admin_quarterly_sales_reports_path
+
+      expect(page).to have_text("Sales reports")
+      expect(page).to have_text("Enqueue sales report jobs with custom date ranges")
+    end
+
+    it "shows country dropdown with full country names" do
+      visit admin_quarterly_sales_reports_path
+
+      expect(page).to have_select("Country", with_options: ["United Kingdom", "United States", "Canada"])
+    end
+
+    it "shows date input fields" do
+      visit admin_quarterly_sales_reports_path
+
+      expect(page).to have_field("Start date", placeholder: "YYYY-MM-DD")
+      expect(page).to have_field("End date", placeholder: "YYYY-MM-DD")
+    end
+
+    it "shows job history section" do
+      visit admin_quarterly_sales_reports_path
+
+      expect(page).to have_text("Job history (last 20)")
+    end
+
+    context "when there are no jobs in history" do
+      it "shows no jobs message" do
+        allow($redis).to receive(:lrange).and_return([])
+
+        visit admin_quarterly_sales_reports_path
+
+        expect(page).to have_text("No jobs enqueued yet.")
+      end
+    end
+
+    context "when there are jobs in history" do
+      before do
+        job_data = [
+          {
+            job_id: "123",
+            country_code: "GB",
+            start_date: "2023-01-01",
+            end_date: "2023-03-31",
+            enqueued_at: Time.current.to_s,
+            status: "processing"
+          }.to_json
+        ]
+        allow($redis).to receive(:lrange).with(RedisKey.quarterly_sales_report_jobs, 0, 19).and_return(job_data)
+      end
+
+      it "displays job history table" do
+        visit admin_quarterly_sales_reports_path
+
+        expect(page).to have_table
+        expect(page).to have_text("GB")
+        expect(page).to have_text("2023-01-01 to 2023-03-31")
+        expect(page).to have_text("processing")
+      end
+    end
+  end
+
+  describe "POST /admin/quarterly_sales_reports" do
+    before do
+      allow($redis).to receive(:lpush)
+      allow($redis).to receive(:ltrim)
+    end
+
+    it "enqueues a job when form is submitted" do
+      visit admin_quarterly_sales_reports_path
+
+      select "United Kingdom", from: "Country"
+      fill_in "Start date", with: "2023-01-01"
+      fill_in "End date", with: "2023-03-31"
+      click_button "Enqueue report job"
+
+      expect(GenerateQuarterlySalesReportJob).to have_enqueued_sidekiq_job(
+        "GB",
+        Date.new(2023, 1, 1),
+        Date.new(2023, 3, 31),
+        true,
+        nil
+      )
+      expect(page).to have_text("Sales report job enqueued successfully!")
+    end
+
+    it "submits alpha2 country code even when full name is displayed" do
+      visit admin_quarterly_sales_reports_path
+
+      select "Australia", from: "Country"
+      fill_in "Start date", with: "2023-04-01"
+      fill_in "End date", with: "2023-06-30"
+      click_button "Enqueue report job"
+
+      expect(GenerateQuarterlySalesReportJob).to have_enqueued_sidekiq_job(
+        "AU",
+        Date.new(2023, 4, 1),
+        Date.new(2023, 6, 30),
+        true,
+        nil
+      )
+    end
+  end
+end
---FILE---
@@ -1,21 +1,46 @@
 # frozen_string_literal: true
 
 class Admin::QuarterlySalesReportsController < Admin::BaseController
+  before_action :set_react_component_props, only: [:index]
+
   def index
-    @title = "Sales reports"
-    @countries = Compliance::Countries.for_select.map { |alpha2, name| [name, alpha2] }
-    @job_history = fetch_job_history
   end
 
   def create
     country_code = params[:quarterly_sales_report][:country_code]
-    start_date = Date.parse(params[:quarterly_sales_report][:start_date])
-    end_date = Date.parse(params[:quarterly_sales_report][:end_date])
+    start_date_str = params[:quarterly_sales_report][:start_date]
+    end_date_str = params[:quarterly_sales_report][:end_date]
+
+    # Validate country code
+    if country_code.blank?
+      return render json: { error: "Please select a country" }, status: :unprocessable_entity
+    end
+
+    unless ISO3166::Country[country_code]
+      return render json: { error: "Invalid country code" }, status: :unprocessable_entity
+    end
+
+    # Validate and parse dates
+    begin
+      start_date = Date.parse(start_date_str)
+      end_date = Date.parse(end_date_str)
+    rescue Date::Error, ArgumentError
+      return render json: { error: "Invalid date format. Please use YYYY-MM-DD format" }, status: :unprocessable_entity
+    end
+
+    # Validate date range
+    if start_date > end_date
+      return render json: { error: "Start date must be before end date" }, status: :unprocessable_entity
+    end
+
+    if start_date > Date.current
+      return render json: { error: "Start date cannot be in the future" }, status: :unprocessable_entity
+    end
 
     job_id = GenerateQuarterlySalesReportJob.perform_async(
       country_code,
-      start_date,
-      end_date,
+      start_date.to_s,
+      end_date.to_s,
       true,
       nil
     )
@@ -26,6 +51,16 @@ def create
   end
 
   private
+    def set_react_component_props
+      @react_component_props = {
+        title: "Sales reports",
+        countries: Compliance::Countries.for_select.map { |alpha2, name| [name, alpha2] },
+        job_history: fetch_job_history,
+        form_action: admin_quarterly_sales_reports_path,
+        authenticity_token: form_authenticity_token
+      }
+    end
+
     def fetch_job_history
       job_data = $redis.lrange(RedisKey.quarterly_sales_report_jobs, 0, 19)
       job_data.map { |data| JSON.parse(data) }
---FILE---
@@ -0,0 +1,117 @@
+import * as React from "react";
+import { createCast } from "ts-safe-cast";
+
+import { register } from "$app/utils/serverComponentUtil";
+
+import { Form } from "$app/components/Admin/Form";
+import { showAlert } from "$app/components/server-components/Alert";
+
+type JobHistoryItem = {
+  job_id: string;
+  country_code: string;
+  start_date: string;
+  end_date: string;
+  enqueued_at: string;
+  status: string;
+};
+
+type Props = {
+  title: string;
+  countries: [string, string][];
+  job_history: JobHistoryItem[];
+  form_action: string;
+  authenticity_token: string;
+};
+
+const AdminQuarterlySalesReportsPage = ({ 
+  title, 
+  countries, 
+  job_history, 
+  form_action, 
+  authenticity_token 
+}: Props) => {
+  return (
+    <main className="stack">
+      <header>
+        <h2>{title}</h2>
+      </header>
+      
+      <Form
+        url={form_action}
+        method="POST"
+        confirmMessage={false}
+        onSuccess={() => showAlert("Sales report job enqueued successfully!", "success")}
+      >
+        {(isLoading) => (
+          <section>
+            <header>Enqueue sales report jobs with custom date ranges</header>
+            
+            <label htmlFor="country_code">Country</label>
+            <select name="quarterly_sales_report[country_code]" id="country_code" required>
+              <option value="">Select country</option>
+              {countries.map(([name, code]) => (
+                <option key={code} value={code}>{name}</option>
+              ))}
+            </select>
+            
+            <label htmlFor="start_date">Start date</label>
+            <input 
+              name="quarterly_sales_report[start_date]" 
+              id="start_date"
+              type="text" 
+              placeholder="YYYY-MM-DD" 
+              className="w-full rounded-md"
+              required 
+            />
+            
+            <label htmlFor="end_date">End date</label>
+            <input 
+              name="quarterly_sales_report[end_date]" 
+              id="end_date"
+              type="text" 
+              placeholder="YYYY-MM-DD" 
+              className="w-full rounded-md"
+              required 
+            />
+            
+            <button type="submit" className="button primary" disabled={isLoading}>
+              {isLoading ? "Enqueueing..." : "Enqueue report job"}
+            </button>
+            
+            <input type="hidden" name="authenticity_token" value={authenticity_token} />
+          </section>
+        )}
+      </Form>
+      
+      <section>
+        <header>Job history (last 20)</header>
+        {job_history.length > 0 ? (
+          <table>
+            <thead>
+              <tr>
+                <th>Country</th>
+                <th>Date range</th>
+                <th>Enqueued at</th>
+                <th>Status</th>
+              </tr>
+            </thead>
+            <tbody>
+              {job_history.map((job, index) => (
+                <tr key={index}>
+                  <td>{job.country_code}</td>
+                  <td>{job.start_date} to {job.end_date}</td>
+                  <td>{new Date(job.enqueued_at).toLocaleString()}</td>
+                  <td>{job.status}</td>
+                </tr>
+              ))}
+            </tbody>
+          </table>
+        ) : (
+          <p>No jobs enqueued yet.</p>
+        )}
+      </section>
+    </main>
+  );
+};
+
+export default register({ component: AdminQuarterlySalesReportsPage, propParser: createCast() });
---FILE---
@@ -5,9 +5,10 @@ import BasePage from "$app/utils/base_page";
 
 import AdminNav from "$app/components/server-components/Admin/Nav";
 import AdminSearchPopover from "$app/components/server-components/Admin/SearchPopover";
+import AdminQuarterlySalesReportsPage from "$app/components/server-components/Admin/QuarterlySalesReportsPage";
 
 BasePage.initialize();
-ReactOnRails.register({ AdminNav, AdminSearchPopover });
+ReactOnRails.register({ AdminNav, AdminSearchPopover, AdminQuarterlySalesReportsPage });
 
 let clipboard: Clipboard | null = null;
 
---FILE---
@@ -1,51 +1,4 @@
 <%= load_pack("admin") %>
 
-<%= form_for :quarterly_sales_report, url: admin_quarterly_sales_reports_path, method: :post do |f| %>
-  <section>
-    <header>
-      Enqueue sales report jobs with custom date ranges
-    </header>
-
-    <%= f.label "Country" %>
-    <%= f.select :country_code, options_for_select(@countries), { prompt: "Select country" } %>
-
-    <%= f.label "Start date" %>
-    <%= f.text_field :start_date, placeholder: "YYYY-MM-DD", class: "w-full rounded-md" %>
-
-    <%= f.label "End date" %>
-    <%= f.text_field :end_date, placeholder: "YYYY-MM-DD", class: "w-full rounded-md" %>
-
-    <%= button_tag "Enqueue report job", type: :submit, class: "button primary" %>
-  </section>
-<% end %>
-
-<section>
-  <header>
-    Job history (last 20)
-  </header>
-  
-  <% if @job_history.any? %>
-    <table>
-      <thead>
-        <tr>
-          <th>Country</th>
-          <th>Date range</th>
-          <th>Enqueued at</th>
-          <th>Status</th>
-        </tr>
-      </thead>
-      <tbody>
-        <% @job_history.each do |job| %>
-          <tr>
-            <td><%= job["country_code"] %></td>
-            <td><%= job["start_date"] %> to <%= job["end_date"] %></td>
-            <td><%= Time.parse(job["enqueued_at"]).strftime("%Y-%m-%d %H:%M") %></td>
-            <td><%= job["status"] %></td>
-          </tr>
-        <% end %>
-      </tbody>
-    </table>
-  <% else %>
-    <p>No jobs enqueued yet.</p>
-  <% end %>
-</section>
+<%= react_component "Alert", props: { initial: nil }, prerender: true %>
+<%= react_component "AdminQuarterlySalesReportsPage", props: @react_component_props, prerender: true %>
---FILE---
@@ -21,27 +21,27 @@
       expect(response).to render_template(:index)
     end
 
-    it "sets the page title" do
-      get :index
-
-      expect(assigns(:title)).to eq("Sales reports")
-    end
-
-    it "loads countries for dropdown" do
+    it "sets React component props" do
+      allow($redis).to receive(:lrange).with(RedisKey.quarterly_sales_report_jobs, 0, 19).and_return(['{"job_id":"123","status":"processing"}'])
+      
       get :index
 
-      expect(assigns(:countries)).to be_present
-      expect(assigns(:countries).first).to be_an(Array)
-      expect(assigns(:countries).first.size).to eq(2)
+      expect(assigns(:react_component_props)).to be_present
+      expect(assigns(:react_component_props)[:title]).to eq("Sales reports")
+      expect(assigns(:react_component_props)[:countries]).to be_present
+      expect(assigns(:react_component_props)[:job_history]).to be_present
+      expect(assigns(:react_component_props)[:form_action]).to eq(admin_quarterly_sales_reports_path)
+      expect(assigns(:react_component_props)[:authenticity_token]).to be_present
     end
 
     it "loads job history from Redis" do
       allow($redis).to receive(:lrange).with(RedisKey.quarterly_sales_report_jobs, 0, 19).and_return(['{"job_id":"123","status":"processing"}'])
       
       get :index
 
-      expect(assigns(:job_history)).to be_present
-      expect(assigns(:job_history).first["job_id"]).to eq("123")
+      job_history = assigns(:react_component_props)[:job_history]
+      expect(job_history).to be_present
+      expect(job_history.first["job_id"]).to eq("123")
     end
   end
 
@@ -64,13 +64,13 @@
       allow($redis).to receive(:ltrim)
     end
 
-    it "enqueues a GenerateQuarterlySalesReportJob" do
+    it "enqueues a GenerateQuarterlySalesReportJob with string dates" do
       post :create, params: params
 
       expect(GenerateQuarterlySalesReportJob).to have_enqueued_sidekiq_job(
         country_code,
-        Date.parse(start_date),
-        Date.parse(end_date),
+        start_date,
+        end_date,
         true,
         nil
       )
@@ -90,22 +90,41 @@
       expect(flash[:notice]).to eq("Sales report job enqueued successfully!")
     end
 
-    it "parses dates correctly" do
+    it "converts dates to strings before passing to job" do
       allow(GenerateQuarterlySalesReportJob).to receive(:perform_async).and_return("job_id_123")
 
       post :create, params: params
 
       expect(GenerateQuarterlySalesReportJob).to have_received(:perform_async).with(
         country_code,
-        Date.new(2023, 1, 1),
-        Date.new(2023, 3, 31),
+        start_date,
+        end_date,
         true,
         nil
       )
     end
   end
 
   describe "private methods" do
+    describe "#set_react_component_props" do
+      it "sets all required props for React component" do
+        allow($redis).to receive(:lrange).with(RedisKey.quarterly_sales_report_jobs, 0, 19).and_return(['{"job_id":"123","status":"processing"}'])
+        
+        controller = described_class.new
+        allow(controller).to receive(:admin_quarterly_sales_reports_path).and_return("/admin/quarterly_sales_reports")
+        allow(controller).to receive(:form_authenticity_token).and_return("test_token")
+        
+        controller.send(:set_react_component_props)
+        props = controller.instance_variable_get(:@react_component_props)
+
+        expect(props[:title]).to eq("Sales reports")
+        expect(props[:countries]).to be_present
+        expect(props[:job_history]).to be_present
+        expect(props[:form_action]).to eq("/admin/quarterly_sales_reports")
+        expect(props[:authenticity_token]).to eq("test_token")
+      end
+    end
+
     describe "#fetch_job_history" do
       it "returns parsed job data from Redis" do
         job_data = ['{"job_id":"123","status":"processing"}', '{"job_id":"456","status":"completed"}']
---FILE---
@@ -10,7 +10,7 @@
   end
 
   describe "GET /admin/quarterly_sales_reports" do
-    it "displays the sales reports page" do
+    it "displays the React sales reports page" do
       visit admin_quarterly_sales_reports_path
 
       expect(page).to have_text("Sales reports")
@@ -20,14 +20,14 @@
     it "shows country dropdown with full country names" do
       visit admin_quarterly_sales_reports_path
 
-      expect(page).to have_select("Country", with_options: ["United Kingdom", "United States", "Canada"])
+      expect(page).to have_select("quarterly_sales_report[country_code]", with_options: ["United Kingdom", "United States", "Canada"])
     end
 
     it "shows date input fields" do
       visit admin_quarterly_sales_reports_path
 
-      expect(page).to have_field("Start date", placeholder: "YYYY-MM-DD")
-      expect(page).to have_field("End date", placeholder: "YYYY-MM-DD")
+      expect(page).to have_field("quarterly_sales_report[start_date]", placeholder: "YYYY-MM-DD")
+      expect(page).to have_field("quarterly_sales_report[end_date]", placeholder: "YYYY-MM-DD")
     end
 
     it "shows job history section" do
@@ -78,18 +78,18 @@
       allow($redis).to receive(:ltrim)
     end
 
-    it "enqueues a job when form is submitted" do
+    it "enqueues a job when React form is submitted" do
       visit admin_quarterly_sales_reports_path
 
-      select "United Kingdom", from: "Country"
-      fill_in "Start date", with: "2023-01-01"
-      fill_in "End date", with: "2023-03-31"
+      select "United Kingdom", from: "quarterly_sales_report[country_code]"
+      fill_in "quarterly_sales_report[start_date]", with: "2023-01-01"
+      fill_in "quarterly_sales_report[end_date]", with: "2023-03-31"
       click_button "Enqueue report job"
 
       expect(GenerateQuarterlySalesReportJob).to have_enqueued_sidekiq_job(
         "GB",
-        Date.new(2023, 1, 1),
-        Date.new(2023, 3, 31),
+        "2023-01-01",
+        "2023-03-31",
         true,
         nil
       )
@@ -99,15 +99,15 @@
     it "submits alpha2 country code even when full name is displayed" do
       visit admin_quarterly_sales_reports_path
 
-      select "Australia", from: "Country"
-      fill_in "Start date", with: "2023-04-01"
-      fill_in "End date", with: "2023-06-30"
+      select "Australia", from: "quarterly_sales_report[country_code]"
+      fill_in "quarterly_sales_report[start_date]", with: "2023-04-01"
+      fill_in "quarterly_sales_report[end_date]", with: "2023-06-30"
       click_button "Enqueue report job"
 
       expect(GenerateQuarterlySalesReportJob).to have_enqueued_sidekiq_job(
         "AU",
-        Date.new(2023, 4, 1),
-        Date.new(2023, 6, 30),
+        "2023-04-01",
+        "2023-06-30",
         true,
         nil
       )
---FILE---
@@ -46,33 +46,45 @@ const AdminQuarterlySalesReportsPage = ({
           <section>
             <header>Enqueue sales report jobs with custom date ranges</header>
             
-            <label htmlFor="country_code">Country</label>
-            <select name="quarterly_sales_report[country_code]" id="country_code" required>
-              <option value="">Select country</option>
-              {countries.map(([name, code]) => (
-                <option key={code} value={code}>{name}</option>
-              ))}
-            </select>
+            <fieldset>
+              <legend>
+                <label htmlFor="country_code">Country</label>
+              </legend>
+              <select 
+                name="quarterly_sales_report[country_code]" 
+                id="country_code" 
+                required
+              >
+                <option value="">Select country</option>
+                {countries.map(([name, code]) => (
+                  <option key={code} value={code}>{name}</option>
+                ))}
+              </select>
+            </fieldset>
             
-            <label htmlFor="start_date">Start date</label>
-            <input 
-              name="quarterly_sales_report[start_date]" 
-              id="start_date"
-              type="text" 
-              placeholder="YYYY-MM-DD" 
-              className="w-full rounded-md"
-              required 
-            />
+            <fieldset>
+              <legend>
+                <label htmlFor="start_date">Start date</label>
+              </legend>
+              <input 
+                name="quarterly_sales_report[start_date]" 
+                id="start_date"
+                type="date" 
+                required
+              />
+            </fieldset>
             
-            <label htmlFor="end_date">End date</label>
-            <input 
-              name="quarterly_sales_report[end_date]" 
-              id="end_date"
-              type="text" 
-              placeholder="YYYY-MM-DD" 
-              className="w-full rounded-md"
-              required 
-            />
+            <fieldset>
+              <legend>
+                <label htmlFor="end_date">End date</label>
+              </legend>
+              <input 
+                name="quarterly_sales_report[end_date]" 
+                id="end_date"
+                type="date" 
+                required
+              />
+            </fieldset>
             
             <button type="submit" className="button primary" disabled={isLoading}>
               {isLoading ? "Enqueueing..." : "Enqueue report job"}
---FILE---
@@ -14,6 +14,7 @@ import AdminNav from "$app/components/server-components/Admin/Nav";
 import AdminProductAttributesAndInfo from "$app/components/server-components/Admin/ProductAttributesAndInfo";
 import AdminProductPurchases from "$app/components/server-components/Admin/ProductPurchases";
 import AdminProductStats from "$app/components/server-components/Admin/ProductStats";
+import AdminQuarterlySalesReportsPage from "$app/components/server-components/Admin/QuarterlySalesReportsPage";
 import AdminResendReceiptForm from "$app/components/server-components/Admin/ResendReceiptForm";
 import AdminSearchPopover from "$app/components/server-components/Admin/SearchPopover";
 import AdminSuspendForFraudForm from "$app/components/server-components/Admin/SuspendForFraudForm";
@@ -111,6 +112,7 @@ ReactOnRails.register({
   AdminProductAttributesAndInfo,
   AdminProductPurchases,
   AdminProductStats,
+  AdminQuarterlySalesReportsPage,
   AdminResendReceiptForm,
   AdminSearchPopover,
   AdminSuspendForFraudForm,
---FILE---
@@ -13,6 +13,7 @@ type JobHistoryItem = {
   end_date: string;
   enqueued_at: string;
   status: string;
+  download_url?: string;
 };
 
 type Props = {
@@ -31,98 +32,116 @@ const AdminQuarterlySalesReportsPage = ({
   authenticity_token 
 }: Props) => {
   return (
-    <main className="stack">
-      <header>
-        <h2>{title}</h2>
-      </header>
+    <div className="paragraphs">
+      <div className="card">
+        <div className="paragraphs">
+          <header>
+            <h2>{title}</h2>
+          </header>
+          
+          <Form
+            url={form_action}
+            method="POST"
+            confirmMessage={false}
+            onSuccess={() => showAlert("Sales report job enqueued successfully!", "success")}
+          >
+            {(isLoading) => (
+              <section>
+                <header>Enqueue sales report jobs with custom date ranges</header>
+                
+                <fieldset>
+                  <legend>
+                    <label htmlFor="country_code">Country</label>
+                  </legend>
+                  <select 
+                    name="quarterly_sales_report[country_code]" 
+                    id="country_code" 
+                    required
+                  >
+                    <option value="">Select country</option>
+                    {countries.map(([name, code]) => (
+                      <option key={code} value={code}>{name}</option>
+                    ))}
+                  </select>
+                </fieldset>
+                
+                <fieldset>
+                  <legend>
+                    <label htmlFor="start_date">Start date</label>
+                  </legend>
+                  <input 
+                    name="quarterly_sales_report[start_date]" 
+                    id="start_date"
+                    type="date" 
+                    required
+                  />
+                </fieldset>
+                
+                <fieldset>
+                  <legend>
+                    <label htmlFor="end_date">End date</label>
+                  </legend>
+                  <input 
+                    name="quarterly_sales_report[end_date]" 
+                    id="end_date"
+                    type="date" 
+                    required
+                  />
+                </fieldset>
+                
+                <button type="submit" className="button primary" disabled={isLoading}>
+                  {isLoading ? "Enqueueing..." : "Enqueue report job"}
+                </button>
+                
+                <input type="hidden" name="authenticity_token" value={authenticity_token} />
+              </section>
+            )}
+          </Form>
+        </div>
+      </div>
       
-      <Form
-        url={form_action}
-        method="POST"
-        confirmMessage={false}
-        onSuccess={() => showAlert("Sales report job enqueued successfully!", "success")}
-      >
-        {(isLoading) => (
-          <section>
-            <header>Enqueue sales report jobs with custom date ranges</header>
-            
-            <fieldset>
-              <legend>
-                <label htmlFor="country_code">Country</label>
-              </legend>
-              <select 
-                name="quarterly_sales_report[country_code]" 
-                id="country_code" 
-                required
-              >
-                <option value="">Select country</option>
-                {countries.map(([name, code]) => (
-                  <option key={code} value={code}>{name}</option>
-                ))}
-              </select>
-            </fieldset>
-            
-            <fieldset>
-              <legend>
-                <label htmlFor="start_date">Start date</label>
-              </legend>
-              <input 
-                name="quarterly_sales_report[start_date]" 
-                id="start_date"
-                type="date" 
-                required
-              />
-            </fieldset>
-            
-            <fieldset>
-              <legend>
-                <label htmlFor="end_date">End date</label>
-              </legend>
-              <input 
-                name="quarterly_sales_report[end_date]" 
-                id="end_date"
-                type="date" 
-                required
-              />
-            </fieldset>
-            
-            <button type="submit" className="button primary" disabled={isLoading}>
-              {isLoading ? "Enqueueing..." : "Enqueue report job"}
-            </button>
-            
-            <input type="hidden" name="authenticity_token" value={authenticity_token} />
-          </section>
-        )}
-      </Form>
-      
-      <section>
-        <header>Job history (last 20)</header>
-        {job_history.length > 0 ? (
-          <table>
-            <thead>
-              <tr>
-                <th>Country</th>
-                <th>Date range</th>
-                <th>Enqueued at</th>
-                <th>Status</th>
-              </tr>
-            </thead>
-            <tbody>
-              {job_history.map((job, index) => (
-                <tr key={index}>
-                  <td>{job.country_code}</td>
-                  <td>{job.start_date} to {job.end_date}</td>
-                  <td>{new Date(job.enqueued_at).toLocaleString()}</td>
-                  <td>{job.status}</td>
+      <div className="card">
+        <div className="paragraphs">
+          <header>Job history (last 20)</header>
+          {job_history.length > 0 ? (
+            <table>
+              <thead>
+                <tr>
+                  <th>Country</th>
+                  <th>Date range</th>
+                  <th>Enqueued at</th>
+                  <th>Status</th>
+                  <th>Download</th>
                 </tr>
-              ))}
-            </tbody>
-          </table>
-        ) : (
-          <p>No jobs enqueued yet.</p>
-        )}
-      </section>
-    </main>
+              </thead>
+              <tbody>
+                {job_history.map((job, index) => (
+                  <tr key={index}>
+                    <td>{job.country_code}</td>
+                    <td>{job.start_date} to {job.end_date}</td>
+                    <td>{new Date(job.enqueued_at).toLocaleString()}</td>
+                    <td>{job.status}</td>
+                    <td>
+                      {job.status === "completed" && job.download_url ? (
+                        <a href={job.download_url} className="button small" target="_blank" rel="noopener noreferrer">
+                          Download CSV
+                        </a>
+                      ) : (
+                        <span>-</span>
+                      )}
+                    </td>
+                  </tr>
+                ))}
+              </tbody>
+            </table>
+          ) : (
+            <div className="placeholder">
+              <h2>No jobs enqueued yet.</h2>
+            </div>
+          )}
+        </div>
+      </div>
+    </div>
   );
 };
 
---FILE---
@@ -53,7 +53,7 @@ def perform(country_code, start_date, end_date, send_notification = true, s3_pre
       if send_notification
         message = "#{country.common_name} sales report (#{start_time_of_quarter.to_date} to #{end_time_of_quarter.to_date}) is ready - #{s3_signed_url}"
         SlackMessageWorker.perform_async("payments", slack_sender(country_code), message, "green")
-        update_job_status_to_completed(country_code, start_time_of_quarter, end_time_of_quarter)
+        update_job_status_to_completed(country_code, start_time_of_quarter, end_time_of_quarter, s3_signed_url)
       end
     ensure
       temp_file.close
@@ -86,7 +86,7 @@ def slack_sender(country_code)
       end
     end
 
-    def update_job_status_to_completed(country_code, start_time, end_time)
+    def update_job_status_to_completed(country_code, start_time, end_time, download_url = nil)
       job_data = $redis.lrange(RedisKey.quarterly_sales_report_jobs, 0, 19)
       job_data.each_with_index do |data, index|
         job = JSON.parse(data)
@@ -95,6 +95,7 @@ def update_job_status_to_completed(country_code, start_time, end_time)
            job["end_date"] == end_time.to_date.to_s &&
            job["status"] == "processing"
           job["status"] = "completed"
+          job["download_url"] = download_url if download_url
           $redis.lset(RedisKey.quarterly_sales_report_jobs, index, job.to_json)
           break
         end
---FILE---
@@ -65,7 +65,11 @@ export const Nav = ({ title, current_user }: Props) => {
         <NavLink text="Sidekiq" icon="lighting-fill" href={Routes.admin_sidekiq_web_url(routeParams)} />
         <NavLink text="Features" icon="solid-flag" href={Routes.admin_flipper_ui_url(routeParams)} />
         <NavLink text="Refund queue" icon="solid-currency-dollar" href={Routes.admin_refund_queue_url(routeParams)} />
-        <NavLink text="Sales reports" icon="bar-chart-fill" href={Routes.admin_quarterly_sales_reports_url(routeParams)} />
+        <NavLink
+          text="Sales reports"
+          icon="bar-chart-fill"
+          href={Routes.admin_quarterly_sales_reports_url(routeParams)}
+        />
       </section>
     </NavFramework>
   );
---FILE---
@@ -24,125 +24,107 @@ type Props = {
   authenticity_token: string;
 };
 
-const AdminQuarterlySalesReportsPage = ({ 
-  title, 
-  countries, 
-  job_history, 
-  form_action, 
-  authenticity_token 
-}: Props) => {
-  return (
-    <div className="paragraphs">
-      <div className="card">
-        <div className="paragraphs">
-          <header>
-            <h2>{title}</h2>
-          </header>
-          
-          <Form
-            url={form_action}
-            method="POST"
-            confirmMessage={false}
-            onSuccess={() => showAlert("Sales report job enqueued successfully!", "success")}
-          >
-            {(isLoading) => (
-              <section>
-                <header>Enqueue sales report jobs with custom date ranges</header>
-                
-                <fieldset>
-                  <legend>
-                    <label htmlFor="country_code">Country</label>
-                  </legend>
-                  <select 
-                    name="quarterly_sales_report[country_code]" 
-                    id="country_code" 
-                    required
-                  >
-                    <option value="">Select country</option>
-                    {countries.map(([name, code]) => (
-                      <option key={code} value={code}>{name}</option>
-                    ))}
-                  </select>
-                </fieldset>
-                
-                <fieldset>
-                  <legend>
-                    <label htmlFor="start_date">Start date</label>
-                  </legend>
-                  <input 
-                    name="quarterly_sales_report[start_date]" 
-                    id="start_date"
-                    type="date" 
-                    required
-                  />
-                </fieldset>
-                
-                <fieldset>
-                  <legend>
-                    <label htmlFor="end_date">End date</label>
-                  </legend>
-                  <input 
-                    name="quarterly_sales_report[end_date]" 
-                    id="end_date"
-                    type="date" 
-                    required
-                  />
-                </fieldset>
-                
-                <button type="submit" className="button primary" disabled={isLoading}>
-                  {isLoading ? "Enqueueing..." : "Enqueue report job"}
-                </button>
-                
-                <input type="hidden" name="authenticity_token" value={authenticity_token} />
-              </section>
-            )}
-          </Form>
-        </div>
+const AdminQuarterlySalesReportsPage = ({ title, countries, job_history, form_action, authenticity_token }: Props) => (
+  <div className="paragraphs">
+    <div className="card">
+      <div className="paragraphs">
+        <header>
+          <h2>{title}</h2>
+        </header>
+
+        <Form
+          url={form_action}
+          method="POST"
+          confirmMessage={false}
+          onSuccess={() => showAlert("Sales report job enqueued successfully!", "success")}
+        >
+          {(isLoading) => (
+            <section>
+              <header>Enqueue sales report jobs with custom date ranges</header>
+
+              <fieldset>
+                <legend>
+                  <label htmlFor="country_code">Country</label>
+                </legend>
+                <select name="quarterly_sales_report[country_code]" id="country_code" required>
+                  <option value="">Select country</option>
+                  {countries.map(([name, code]) => (
+                    <option key={code} value={code}>
+                      {name}
+                    </option>
+                  ))}
+                </select>
+              </fieldset>
+
+              <fieldset>
+                <legend>
+                  <label htmlFor="start_date">Start date</label>
+                </legend>
+                <input name="quarterly_sales_report[start_date]" id="start_date" type="date" required />
+              </fieldset>
+
+              <fieldset>
+                <legend>
+                  <label htmlFor="end_date">End date</label>
+                </legend>
+                <input name="quarterly_sales_report[end_date]" id="end_date" type="date" required />
+              </fieldset>
+
+              <button type="submit" className="button primary" disabled={isLoading}>
+                {isLoading ? "Enqueueing..." : "Enqueue report job"}
+              </button>
+
+              <input type="hidden" name="authenticity_token" value={authenticity_token} />
+            </section>
+          )}
+        </Form>
       </div>
-      
-      <div className="card">
-        <div className="paragraphs">
-          <header>Job history (last 20)</header>
-          {job_history.length > 0 ? (
-            <table>
-              <thead>
-                <tr>
-                  <th>Country</th>
-                  <th>Date range</th>
-                  <th>Enqueued at</th>
-                  <th>Status</th>
-                  <th>Download</th>
+    </div>
+
+    <div className="card">
+      <div className="paragraphs">
+        <header>Job history (last 20)</header>
+        {job_history.length > 0 ? (
+          <table>
+            <thead>
+              <tr>
+                <th>Country</th>
+                <th>Date range</th>
+                <th>Enqueued at</th>
+                <th>Status</th>
+                <th>Download</th>
+              </tr>
+            </thead>
+            <tbody>
+              {job_history.map((job, index) => (
+                <tr key={index}>
+                  <td>{job.country_code}</td>
+                  <td>
+                    {job.start_date} to {job.end_date}
+                  </td>
+                  <td>{new Date(job.enqueued_at).toLocaleString()}</td>
+                  <td>{job.status}</td>
+                  <td>
+                    {job.status === "completed" && job.download_url ? (
+                      <a href={job.download_url} className="button small" target="_blank" rel="noopener noreferrer">
+                        Download CSV
+                      </a>
+                    ) : (
+                      <span>-</span>
+                    )}
+                  </td>
                 </tr>
-              </thead>
-              <tbody>
-                {job_history.map((job, index) => (
-                  <tr key={index}>
-                    <td>{job.country_code}</td>
-                    <td>{job.start_date} to {job.end_date}</td>
-                    <td>{new Date(job.enqueued_at).toLocaleString()}</td>
-                    <td>{job.status}</td>
-                    <td>
-                      {job.status === "completed" && job.download_url ? (
-                        <a href={job.download_url} className="button small" target="_blank" rel="noopener noreferrer">
-                          Download CSV
-                        </a>
-                      ) : (
-                        <span>-</span>
-                      )}
-                    </td>
-                  </tr>
-                ))}
-              </tbody>
-            </table>
-          ) : (
-            <div className="placeholder">
-              <h2>No jobs enqueued yet.</h2>
-            </div>
-          )}
-        </div>
+              ))}
+            </tbody>
+          </table>
+        ) : (
+          <div className="placeholder">
+            <h2>No jobs enqueued yet.</h2>
+          </div>
+        )}
       </div>
     </div>
-  );
-};
+  </div>
+);
 
 export default register({ component: AdminQuarterlySalesReportsPage, propParser: createCast() });
---FILE---
@@ -4,8 +4,8 @@ import ReactOnRails from "react-on-rails";
 import BasePage from "$app/utils/base_page";
 
 import AdminNav from "$app/components/server-components/Admin/Nav";
-import AdminSearchPopover from "$app/components/server-components/Admin/SearchPopover";
 import AdminQuarterlySalesReportsPage from "$app/components/server-components/Admin/QuarterlySalesReportsPage";
+import AdminSearchPopover from "$app/components/server-components/Admin/SearchPopover";
 
 BasePage.initialize();
 ReactOnRails.register({ AdminNav, AdminSearchPopover, AdminQuarterlySalesReportsPage });
---FILE---
@@ -86,7 +86,7 @@ def slack_sender(country_code)
       end
     end
 
-    def update_job_status_to_completed(country_code, start_time, end_time, download_url = nil)
+    def update_job_status_to_completed(country_code, start_time, end_time, download_url)
       job_data = $redis.lrange(RedisKey.quarterly_sales_report_jobs, 0, 19)
       job_data.each_with_index do |data, index|
         job = JSON.parse(data)
@@ -95,7 +95,7 @@ def update_job_status_to_completed(country_code, start_time, end_time, download_
            job["end_date"] == end_time.to_date.to_s &&
            job["status"] == "processing"
           job["status"] = "completed"
-          job["download_url"] = download_url if download_url
+          job["download_url"] = download_url
           $redis.lset(RedisKey.quarterly_sales_report_jobs, index, job.to_json)
           break
         end
---FILE---
@@ -24,8 +24,17 @@ type Props = {
   authenticity_token: string;
 };
 
-const AdminQuarterlySalesReportsPage = ({ title, countries, job_history, form_action, authenticity_token }: Props) => (
-  <div className="paragraphs">
+const AdminQuarterlySalesReportsPage = ({ title, countries, job_history, form_action, authenticity_token }: Props) => {
+  const countryCodeToName = React.useMemo(() => {
+    const map: Record<string, string> = {};
+    countries.forEach(([name, code]) => {
+      map[code] = name;
+    });
+    return map;
+  }, [countries]);
+
+  return (
+    <div className="paragraphs">
     <div className="card">
       <div className="paragraphs">
         <header>
@@ -98,7 +107,7 @@ const AdminQuarterlySalesReportsPage = ({ title, countries, job_history, form_ac
             <tbody>
               {job_history.map((job, index) => (
                 <tr key={index}>
-                  <td>{job.country_code}</td>
+                  <td>{countryCodeToName[job.country_code] || job.country_code}</td>
                   <td>
                     {job.start_date} to {job.end_date}
                   </td>
@@ -125,6 +134,7 @@ const AdminQuarterlySalesReportsPage = ({ title, countries, job_history, form_ac
       </div>
     </div>
   </div>
-);
+  );
+};
 
 export default register({ component: AdminQuarterlySalesReportsPage, propParser: createCast() });
---FILE---
@@ -13,28 +13,28 @@ def create
 
     # Validate country code
     if country_code.blank?
-      return render json: { error: "Please select a country" }, status: :unprocessable_entity
+      return render json: { message: "Please select a country" }, status: :unprocessable_entity
     end
 
     unless ISO3166::Country[country_code]
-      return render json: { error: "Invalid country code" }, status: :unprocessable_entity
+      return render json: { message: "Invalid country code" }, status: :unprocessable_entity
     end
 
     # Validate and parse dates
     begin
       start_date = Date.parse(start_date_str)
       end_date = Date.parse(end_date_str)
     rescue Date::Error, ArgumentError
-      return render json: { error: "Invalid date format. Please use YYYY-MM-DD format" }, status: :unprocessable_entity
+      return render json: { message: "Invalid date format. Please use YYYY-MM-DD format" }, status: :unprocessable_entity
     end
 
     # Validate date range
     if start_date > end_date
-      return render json: { error: "Start date must be before end date" }, status: :unprocessable_entity
+      return render json: { message: "Start date must be before end date" }, status: :unprocessable_entity
     end
 
     if start_date > Date.current
-      return render json: { error: "Start date cannot be in the future" }, status: :unprocessable_entity
+      return render json: { message: "Start date cannot be in the future" }, status: :unprocessable_entity
     end
 
     job_id = GenerateQuarterlySalesReportJob.perform_async(
@@ -47,7 +47,7 @@ def create
 
     store_job_details(job_id, country_code, start_date, end_date)
 
-    redirect_to admin_quarterly_sales_reports_path, notice: "Sales report job enqueued successfully!"
+    render json: { success: true, message: "Sales report job enqueued successfully!" }
   end
 
   private
---FILE---
@@ -45,7 +45,10 @@ const AdminQuarterlySalesReportsPage = ({ title, countries, job_history, form_ac
           url={form_action}
           method="POST"
           confirmMessage={false}
-          onSuccess={() => showAlert("Sales report job enqueued successfully!", "success")}
+          onSuccess={() => {
+            showAlert("Sales report job enqueued successfully!", "success");
+            window.location.reload();
+          }}
         >
           {(isLoading) => (
             <section>
---FILE---
@@ -86,7 +86,7 @@ def slack_sender(country_code)
       end
     end
 
-    def update_job_status_to_completed(country_code, start_time, end_time, download_url = nil)
+    def update_job_status_to_completed(country_code, start_time, end_time, download_url)
       job_data = $redis.lrange(RedisKey.quarterly_sales_report_jobs, 0, 19)
       job_data.each_with_index do |data, index|
         job = JSON.parse(data)
@@ -95,7 +95,7 @@ def update_job_status_to_completed(country_code, start_time, end_time, download_
            job["end_date"] == end_time.to_date.to_s &&
            job["status"] == "processing"
           job["status"] = "completed"
-          job["download_url"] = download_url if download_url
+          job["download_url"] = download_url
           $redis.lset(RedisKey.quarterly_sales_report_jobs, index, job.to_json)
           break
         end
---FILE---
@@ -95,7 +95,7 @@ const AdminQuarterlySalesReportsPage = ({ title, countries, job_history, form_ac
 
     <div className="card">
       <div className="paragraphs">
-        <header>Job history (last 20)</header>
+        <header>Job history</header>
         {job_history.length > 0 ? (
           <table>
             <thead>
---FILE---
@@ -33,7 +33,7 @@
     it "shows job history section" do
       visit admin_quarterly_sales_reports_path
 
-      expect(page).to have_text("Job history (last 20)")
+      expect(page).to have_text("Job history")
     end
 
     context "when there are no jobs in history" do
---FILE---
@@ -95,7 +95,7 @@ const AdminQuarterlySalesReportsPage = ({ title, countries, job_history, form_ac
 
     <div className="card">
       <div className="paragraphs">
-        <header>Job history</header>
+        <header><h3>History</h3></header>
         {job_history.length > 0 ? (
           <table>
             <thead>
---FILE---
@@ -33,7 +33,7 @@
     it "shows job history section" do
       visit admin_quarterly_sales_reports_path
 
-      expect(page).to have_text("Job history")
+      expect(page).to have_text("History")
     end
 
     context "when there are no jobs in history" do
---FILE---
@@ -1,15 +1,15 @@
 # frozen_string_literal: true
 
-class Admin::QuarterlySalesReportsController < Admin::BaseController
+class Admin::SalesReportsController < Admin::BaseController
   before_action :set_react_component_props, only: [:index]
 
   def index
   end
 
   def create
-    country_code = params[:quarterly_sales_report][:country_code]
-    start_date_str = params[:quarterly_sales_report][:start_date]
-    end_date_str = params[:quarterly_sales_report][:end_date]
+    country_code = params[:sales_report][:country_code]
+    start_date_str = params[:sales_report][:start_date]
+    end_date_str = params[:sales_report][:end_date]
 
     # Validate country code
     if country_code.blank?
@@ -37,7 +37,7 @@ def create
       return render json: { message: "Start date cannot be in the future" }, status: :unprocessable_entity
     end
 
-    job_id = GenerateQuarterlySalesReportJob.perform_async(
+    job_id = GenerateSalesReportJob.perform_async(
       country_code,
       start_date.to_s,
       end_date.to_s,
@@ -56,13 +56,13 @@ def set_react_component_props
         title: "Sales reports",
         countries: Compliance::Countries.for_select.map { |alpha2, name| [name, alpha2] },
         job_history: fetch_job_history,
-        form_action: admin_quarterly_sales_reports_path,
+        form_action: admin_sales_reports_path,
         authenticity_token: form_authenticity_token
       }
     end
 
     def fetch_job_history
-      job_data = $redis.lrange(RedisKey.quarterly_sales_report_jobs, 0, 19)
+      job_data = $redis.lrange(RedisKey.sales_report_jobs, 0, 19)
       job_data.map { |data| JSON.parse(data) }
     rescue JSON::ParserError
       []
@@ -78,7 +78,7 @@ def store_job_details(job_id, country_code, start_date, end_date)
         status: "processing"
       }
 
-      $redis.lpush(RedisKey.quarterly_sales_report_jobs, job_details.to_json)
-      $redis.ltrim(RedisKey.quarterly_sales_report_jobs, 0, 19)
+      $redis.lpush(RedisKey.sales_report_jobs, job_details.to_json)
+      $redis.ltrim(RedisKey.sales_report_jobs, 0, 19)
     end
 end
---FILE---
@@ -68,7 +68,7 @@ export const Nav = ({ title, current_user }: Props) => {
         <NavLink
           text="Sales reports"
           icon="bar-chart-fill"
-          href={Routes.admin_quarterly_sales_reports_url(routeParams)}
+          href={Routes.admin_sales_reports_url(routeParams)}
         />
       </section>
     </NavFramework>
---FILE---
@@ -24,7 +24,7 @@ type Props = {
   authenticity_token: string;
 };
 
-const AdminQuarterlySalesReportsPage = ({ title, countries, job_history, form_action, authenticity_token }: Props) => {
+const AdminSalesReportsPage = ({ title, countries, job_history, form_action, authenticity_token }: Props) => {
   const countryCodeToName = React.useMemo(() => {
     const map: Record<string, string> = {};
     countries.forEach(([name, code]) => {
@@ -58,7 +58,7 @@ const AdminQuarterlySalesReportsPage = ({ title, countries, job_history, form_ac
                 <legend>
                   <label htmlFor="country_code">Country</label>
                 </legend>
-                <select name="quarterly_sales_report[country_code]" id="country_code" required>
+                <select name="sales_report[country_code]" id="country_code" required>
                   <option value="">Select country</option>
                   {countries.map(([name, code]) => (
                     <option key={code} value={code}>
@@ -72,14 +72,14 @@ const AdminQuarterlySalesReportsPage = ({ title, countries, job_history, form_ac
                 <legend>
                   <label htmlFor="start_date">Start date</label>
                 </legend>
-                <input name="quarterly_sales_report[start_date]" id="start_date" type="date" required />
+                <input name="sales_report[start_date]" id="start_date" type="date" required />
               </fieldset>
 
               <fieldset>
                 <legend>
                   <label htmlFor="end_date">End date</label>
                 </legend>
-                <input name="quarterly_sales_report[end_date]" id="end_date" type="date" required />
+                <input name="sales_report[end_date]" id="end_date" type="date" required />
               </fieldset>
 
               <button type="submit" className="button primary" disabled={isLoading}>
@@ -140,4 +140,4 @@ const AdminQuarterlySalesReportsPage = ({ title, countries, job_history, form_ac
   );
 };
 
-export default register({ component: AdminQuarterlySalesReportsPage, propParser: createCast() });
+export default register({ component: AdminSalesReportsPage, propParser: createCast() });
---FILE---
@@ -14,7 +14,7 @@ import AdminNav from "$app/components/server-components/Admin/Nav";
 import AdminProductAttributesAndInfo from "$app/components/server-components/Admin/ProductAttributesAndInfo";
 import AdminProductPurchases from "$app/components/server-components/Admin/ProductPurchases";
 import AdminProductStats from "$app/components/server-components/Admin/ProductStats";
-import AdminQuarterlySalesReportsPage from "$app/components/server-components/Admin/QuarterlySalesReportsPage";
+import AdminSalesReportsPage from "$app/components/server-components/Admin/SalesReportsPage";
 import AdminResendReceiptForm from "$app/components/server-components/Admin/ResendReceiptForm";
 import AdminSearchPopover from "$app/components/server-components/Admin/SearchPopover";
 import AdminSuspendForFraudForm from "$app/components/server-components/Admin/SuspendForFraudForm";
@@ -112,7 +112,7 @@ ReactOnRails.register({
   AdminProductAttributesAndInfo,
   AdminProductPurchases,
   AdminProductStats,
-  AdminQuarterlySalesReportsPage,
+  AdminSalesReportsPage,
   AdminResendReceiptForm,
   AdminSearchPopover,
   AdminSuspendForFraudForm,
---FILE---
@@ -43,6 +43,6 @@ def ytd_sales_report_emails = "reports:ytd_sales_report_emails"
     def failed_seller_purchases_watch_minutes = "failed_seller_purchases_watch_minutes"
     def max_seller_failed_purchases_price_cents = "max_seller_failed_purchases_price_cents"
     def seller_age_threshold_days = "seller_age_threshold_days"
-    def quarterly_sales_report_jobs = "quarterly_sales_report_jobs"
+    def sales_report_jobs = "sales_report_jobs"
   end
 end
---FILE---
@@ -14,7 +14,7 @@ def perform
     CreateVatReportJob.perform_async(quarter, quarter_start_date.year)
 
     [Compliance::Countries::GBR, Compliance::Countries::AUS, Compliance::Countries::SGP, Compliance::Countries::NOR].each do |country|
-      GenerateQuarterlySalesReportJob.perform_async(country.alpha2, quarter_start_date.to_s, quarter_end_date.to_s)
+      GenerateSalesReportJob.perform_async(country.alpha2, quarter_start_date.to_s, quarter_end_date.to_s)
     end
   end
 end
---FILE---
@@ -1,6 +1,6 @@
 # frozen_string_literal: true
 
-class GenerateQuarterlySalesReportJob
+class GenerateSalesReportJob
   include Sidekiq::Job
   sidekiq_options retry: 1, queue: :default, lock: :until_executed, on_conflict: :replace
 
@@ -87,7 +87,7 @@ def slack_sender(country_code)
     end
 
     def update_job_status_to_completed(country_code, start_time, end_time, download_url)
-      job_data = $redis.lrange(RedisKey.quarterly_sales_report_jobs, 0, 19)
+      job_data = $redis.lrange(RedisKey.sales_report_jobs, 0, 19)
       job_data.each_with_index do |data, index|
         job = JSON.parse(data)
         if job["country_code"] == country_code &&
@@ -96,7 +96,7 @@ def update_job_status_to_completed(country_code, start_time, end_time, download_
            job["status"] == "processing"
           job["status"] = "completed"
           job["download_url"] = download_url
-          $redis.lset(RedisKey.quarterly_sales_report_jobs, index, job.to_json)
+          $redis.lset(RedisKey.sales_report_jobs, index, job.to_json)
           break
         end
       end
---FILE---
@@ -1,4 +0,0 @@
-<%= load_pack("admin") %>
-
-<%= react_component "Alert", props: { initial: nil }, prerender: true %>
-<%= react_component "AdminQuarterlySalesReportsPage", props: @react_component_props, prerender: true %>
---FILE---
@@ -0,0 +1,4 @@
+<%= load_pack("admin") %>
+
+<%= react_component "Alert", props: { initial: nil }, prerender: true %>
+<%= react_component "AdminSalesReportsPage", props: @react_component_props, prerender: true %>
---FILE---
@@ -102,7 +102,7 @@
     end
   end
 
-  resources :quarterly_sales_reports, only: [:index, :create]
+  resources :sales_reports, only: [:index, :create]
 
   resources :merchant_accounts, only: [:show] do
     member do
---FILE---
@@ -3,7 +3,7 @@
 require "spec_helper"
 require "shared_examples/admin_base_controller_concern"
 
-describe Admin::QuarterlySalesReportsController do
+describe Admin::SalesReportsController do
   render_views
 
   it_behaves_like "inherits from Admin::BaseController"
@@ -22,20 +22,20 @@
     end
 
     it "sets React component props" do
-      allow($redis).to receive(:lrange).with(RedisKey.quarterly_sales_report_jobs, 0, 19).and_return(['{"job_id":"123","status":"processing"}'])
+      allow($redis).to receive(:lrange).with(RedisKey.sales_report_jobs, 0, 19).and_return(['{"job_id":"123","status":"processing"}'])
       
       get :index
 
       expect(assigns(:react_component_props)).to be_present
       expect(assigns(:react_component_props)[:title]).to eq("Sales reports")
       expect(assigns(:react_component_props)[:countries]).to be_present
       expect(assigns(:react_component_props)[:job_history]).to be_present
-      expect(assigns(:react_component_props)[:form_action]).to eq(admin_quarterly_sales_reports_path)
+      expect(assigns(:react_component_props)[:form_action]).to eq(admin_sales_reports_path)
       expect(assigns(:react_component_props)[:authenticity_token]).to be_present
     end
 
     it "loads job history from Redis" do
-      allow($redis).to receive(:lrange).with(RedisKey.quarterly_sales_report_jobs, 0, 19).and_return(['{"job_id":"123","status":"processing"}'])
+      allow($redis).to receive(:lrange).with(RedisKey.sales_report_jobs, 0, 19).and_return(['{"job_id":"123","status":"processing"}'])
       
       get :index
 
@@ -51,7 +51,7 @@
     let(:end_date) { "2023-03-31" }
     let(:params) do
       {
-        quarterly_sales_report: {
+        sales_report: {
           country_code: country_code,
           start_date: start_date,
           end_date: end_date
@@ -64,10 +64,10 @@
       allow($redis).to receive(:ltrim)
     end
 
-    it "enqueues a GenerateQuarterlySalesReportJob with string dates" do
+    it "enqueues a GenerateSalesReportJob with string dates" do
       post :create, params: params
 
-      expect(GenerateQuarterlySalesReportJob).to have_enqueued_sidekiq_job(
+      expect(GenerateSalesReportJob).to have_enqueued_sidekiq_job(
         country_code,
         start_date,
         end_date,
@@ -77,25 +77,25 @@
     end
 
     it "stores job details in Redis" do
-      expect($redis).to receive(:lpush).with(RedisKey.quarterly_sales_report_jobs, anything)
-      expect($redis).to receive(:ltrim).with(RedisKey.quarterly_sales_report_jobs, 0, 19)
+      expect($redis).to receive(:lpush).with(RedisKey.sales_report_jobs, anything)
+      expect($redis).to receive(:ltrim).with(RedisKey.sales_report_jobs, 0, 19)
 
       post :create, params: params
     end
 
     it "redirects with success notice" do
       post :create, params: params
 
-      expect(response).to redirect_to(admin_quarterly_sales_reports_path)
+      expect(response).to redirect_to(admin_sales_reports_path)
       expect(flash[:notice]).to eq("Sales report job enqueued successfully!")
     end
 
     it "converts dates to strings before passing to job" do
-      allow(GenerateQuarterlySalesReportJob).to receive(:perform_async).and_return("job_id_123")
+      allow(GenerateSalesReportJob).to receive(:perform_async).and_return("job_id_123")
 
       post :create, params: params
 
-      expect(GenerateQuarterlySalesReportJob).to have_received(:perform_async).with(
+      expect(GenerateSalesReportJob).to have_received(:perform_async).with(
         country_code,
         start_date,
         end_date,
@@ -108,10 +108,10 @@
   describe "private methods" do
     describe "#set_react_component_props" do
       it "sets all required props for React component" do
-        allow($redis).to receive(:lrange).with(RedisKey.quarterly_sales_report_jobs, 0, 19).and_return(['{"job_id":"123","status":"processing"}'])
+        allow($redis).to receive(:lrange).with(RedisKey.sales_report_jobs, 0, 19).and_return(['{"job_id":"123","status":"processing"}'])
         
         controller = described_class.new
-        allow(controller).to receive(:admin_quarterly_sales_reports_path).and_return("/admin/quarterly_sales_reports")
+        allow(controller).to receive(:admin_sales_reports_path).and_return("/admin/sales_reports")
         allow(controller).to receive(:form_authenticity_token).and_return("test_token")
         
         controller.send(:set_react_component_props)
@@ -120,15 +120,15 @@
         expect(props[:title]).to eq("Sales reports")
         expect(props[:countries]).to be_present
         expect(props[:job_history]).to be_present
-        expect(props[:form_action]).to eq("/admin/quarterly_sales_reports")
+        expect(props[:form_action]).to eq("/admin/sales_reports")
         expect(props[:authenticity_token]).to eq("test_token")
       end
     end
 
     describe "#fetch_job_history" do
       it "returns parsed job data from Redis" do
         job_data = ['{"job_id":"123","status":"processing"}', '{"job_id":"456","status":"completed"}']
-        allow($redis).to receive(:lrange).with(RedisKey.quarterly_sales_report_jobs, 0, 19).and_return(job_data)
+        allow($redis).to receive(:lrange).with(RedisKey.sales_report_jobs, 0, 19).and_return(job_data)
 
         controller = described_class.new
         result = controller.send(:fetch_job_history)
@@ -140,7 +140,7 @@
       end
 
       it "returns empty array on JSON parse error" do
-        allow($redis).to receive(:lrange).with(RedisKey.quarterly_sales_report_jobs, 0, 19).and_return(['invalid json'])
+        allow($redis).to receive(:lrange).with(RedisKey.sales_report_jobs, 0, 19).and_return(['invalid json'])
 
         controller = described_class.new
         result = controller.send(:fetch_job_history)
---FILE---
@@ -2,36 +2,36 @@
 
 require "spec_helper"
 
-describe "Admin::QuarterlySalesReportsController", type: :feature, js: true do
+describe "Admin::SalesReportsController", type: :feature, js: true do
   let(:admin) { create(:admin_user) }
 
   before do
     login_as(admin)
   end
 
-  describe "GET /admin/quarterly_sales_reports" do
+  describe "GET /admin/sales_reports" do
     it "displays the React sales reports page" do
-      visit admin_quarterly_sales_reports_path
+      visit admin_sales_reports_path
 
       expect(page).to have_text("Sales reports")
       expect(page).to have_text("Enqueue sales report jobs with custom date ranges")
     end
 
     it "shows country dropdown with full country names" do
-      visit admin_quarterly_sales_reports_path
+      visit admin_sales_reports_path
 
-      expect(page).to have_select("quarterly_sales_report[country_code]", with_options: ["United Kingdom", "United States", "Canada"])
+      expect(page).to have_select("sales_report[country_code]", with_options: ["United Kingdom", "United States", "Canada"])
     end
 
     it "shows date input fields" do
-      visit admin_quarterly_sales_reports_path
+      visit admin_sales_reports_path
 
-      expect(page).to have_field("quarterly_sales_report[start_date]", placeholder: "YYYY-MM-DD")
-      expect(page).to have_field("quarterly_sales_report[end_date]", placeholder: "YYYY-MM-DD")
+      expect(page).to have_field("sales_report[start_date]", placeholder: "YYYY-MM-DD")
+      expect(page).to have_field("sales_report[end_date]", placeholder: "YYYY-MM-DD")
     end
 
     it "shows job history section" do
-      visit admin_quarterly_sales_reports_path
+      visit admin_sales_reports_path
 
       expect(page).to have_text("Job history (last 20)")
     end
@@ -40,7 +40,7 @@
       it "shows no jobs message" do
         allow($redis).to receive(:lrange).and_return([])
 
-        visit admin_quarterly_sales_reports_path
+        visit admin_sales_reports_path
 
         expect(page).to have_text("No jobs enqueued yet.")
       end
@@ -58,11 +58,11 @@
             status: "processing"
           }.to_json
         ]
-        allow($redis).to receive(:lrange).with(RedisKey.quarterly_sales_report_jobs, 0, 19).and_return(job_data)
+        allow($redis).to receive(:lrange).with(RedisKey.sales_report_jobs, 0, 19).and_return(job_data)
       end
 
       it "displays job history table" do
-        visit admin_quarterly_sales_reports_path
+        visit admin_sales_reports_path
 
         expect(page).to have_table
         expect(page).to have_text("GB")
@@ -72,21 +72,21 @@
     end
   end
 
-  describe "POST /admin/quarterly_sales_reports" do
+  describe "POST /admin/sales_reports" do
     before do
       allow($redis).to receive(:lpush)
       allow($redis).to receive(:ltrim)
     end
 
     it "enqueues a job when React form is submitted" do
-      visit admin_quarterly_sales_reports_path
+      visit admin_sales_reports_path
 
-      select "United Kingdom", from: "quarterly_sales_report[country_code]"
-      fill_in "quarterly_sales_report[start_date]", with: "2023-01-01"
-      fill_in "quarterly_sales_report[end_date]", with: "2023-03-31"
+      select "United Kingdom", from: "sales_report[country_code]"
+      fill_in "sales_report[start_date]", with: "2023-01-01"
+      fill_in "sales_report[end_date]", with: "2023-03-31"
       click_button "Enqueue report job"
 
-      expect(GenerateQuarterlySalesReportJob).to have_enqueued_sidekiq_job(
+      expect(GenerateSalesReportJob).to have_enqueued_sidekiq_job(
         "GB",
         "2023-01-01",
         "2023-03-31",
@@ -97,14 +97,14 @@
     end
 
     it "submits alpha2 country code even when full name is displayed" do
-      visit admin_quarterly_sales_reports_path
+      visit admin_sales_reports_path
 
-      select "Australia", from: "quarterly_sales_report[country_code]"
-      fill_in "quarterly_sales_report[start_date]", with: "2023-04-01"
-      fill_in "quarterly_sales_report[end_date]", with: "2023-06-30"
+      select "Australia", from: "sales_report[country_code]"
+      fill_in "sales_report[start_date]", with: "2023-04-01"
+      fill_in "sales_report[end_date]", with: "2023-06-30"
       click_button "Enqueue report job"
 
-      expect(GenerateQuarterlySalesReportJob).to have_enqueued_sidekiq_job(
+      expect(GenerateSalesReportJob).to have_enqueued_sidekiq_job(
         "AU",
         "2023-04-01",
         "2023-06-30",
---FILE---
@@ -8,7 +8,7 @@
       described_class.new.perform
 
       expect(CreateVatReportJob.jobs.size).to eq(0)
-      expect(GenerateQuarterlySalesReportJob.jobs.size).to eq(0)
+      expect(GenerateSalesReportJob.jobs.size).to eq(0)
     end
 
     it "generates reports when the Rails environment is production" do
@@ -18,10 +18,10 @@
 
       expect(CreateVatReportJob).to have_enqueued_sidekiq_job(an_instance_of(Integer), an_instance_of(Integer))
 
-      expect(GenerateQuarterlySalesReportJob).to have_enqueued_sidekiq_job("GB", an_instance_of(String), an_instance_of(String))
-      expect(GenerateQuarterlySalesReportJob).to have_enqueued_sidekiq_job("AU", an_instance_of(String), an_instance_of(String))
-      expect(GenerateQuarterlySalesReportJob).to have_enqueued_sidekiq_job("SG", an_instance_of(String), an_instance_of(String))
-      expect(GenerateQuarterlySalesReportJob).to have_enqueued_sidekiq_job("NO", an_instance_of(String), an_instance_of(String))
+      expect(GenerateSalesReportJob).to have_enqueued_sidekiq_job("GB", an_instance_of(String), an_instance_of(String))
+      expect(GenerateSalesReportJob).to have_enqueued_sidekiq_job("AU", an_instance_of(String), an_instance_of(String))
+      expect(GenerateSalesReportJob).to have_enqueued_sidekiq_job("SG", an_instance_of(String), an_instance_of(String))
+      expect(GenerateSalesReportJob).to have_enqueued_sidekiq_job("NO", an_instance_of(String), an_instance_of(String))
     end
 
     [[2017,  1, 2016, 4],
---FILE---
@@ -2,7 +2,7 @@
 
 require "spec_helper"
 
-describe GenerateQuarterlySalesReportJob do
+describe GenerateSalesReportJob do
   let (:country_code) { "GB" }
   let(:start_date) { Date.new(2015, 1, 1) }
   let (:end_date) { Date.new(2015, 3, 31) }
@@ -143,7 +143,7 @@
     end
 
     it "creates a CSV file for sales into the United Kingdom and does not send slack notification when send_notification is false",
-       vcr: { cassette_name: "GenerateQuarterlySalesReportJob/happy_case/creates_a_CSV_file_for_sales_into_the_United_Kingdom" } do
+       vcr: { cassette_name: "GenerateSalesReportJob/happy_case/creates_a_CSV_file_for_sales_into_the_United_Kingdom" } do
       expect(s3_bucket_double).to receive(:object).ordered.and_return(@s3_object)
 
       described_class.new.perform(country_code, start_date, end_date, false)
@@ -152,7 +152,7 @@
     end
 
     it "creates a CSV file for sales into the United Kingdom and sends slack notification when send_notification is true",
-       vcr: { cassette_name: "GenerateQuarterlySalesReportJob/happy_case/creates_a_CSV_file_for_sales_into_the_United_Kingdom" } do
+       vcr: { cassette_name: "GenerateSalesReportJob/happy_case/creates_a_CSV_file_for_sales_into_the_United_Kingdom" } do
       expect(s3_bucket_double).to receive(:object).ordered.and_return(@s3_object)
 
       described_class.new.perform(country_code, start_date, end_date, true)
@@ -161,7 +161,7 @@
     end
 
     it "creates a CSV file for sales into the United Kingdom and sends slack notification when send_notification is not provided (default behavior)",
-       vcr: { cassette_name: "GenerateQuarterlySalesReportJob/happy_case/creates_a_CSV_file_for_sales_into_the_United_Kingdom" } do
+       vcr: { cassette_name: "GenerateSalesReportJob/happy_case/creates_a_CSV_file_for_sales_into_the_United_Kingdom" } do
       expect(s3_bucket_double).to receive(:object).ordered.and_return(@s3_object)
 
       described_class.new.perform(country_code, start_date, end_date)
---FILE---
@@ -95,7 +95,7 @@ const AdminSalesReportsPage = ({ title, countries, job_history, form_action, aut
 
     <div className="card">
       <div className="paragraphs">
-        <header>Job history (last 20)</header>
+        <header><h3>History</h3></header>
         {job_history.length > 0 ? (
           <table>
             <thead>
---FILE---
@@ -33,7 +33,7 @@
     it "shows job history section" do
       visit admin_sales_reports_path
 
-      expect(page).to have_text("Job history (last 20)")
+      expect(page).to have_text("History")
     end
 
     context "when there are no jobs in history" do
---FILE---
@@ -4,11 +4,11 @@ import ReactOnRails from "react-on-rails";
 import BasePage from "$app/utils/base_page";
 
 import AdminNav from "$app/components/server-components/Admin/Nav";
-import AdminQuarterlySalesReportsPage from "$app/components/server-components/Admin/QuarterlySalesReportsPage";
+import AdminSalesReportsPage from "$app/components/server-components/Admin/SalesReportsPage";
 import AdminSearchPopover from "$app/components/server-components/Admin/SearchPopover";
 
 BasePage.initialize();
-ReactOnRails.register({ AdminNav, AdminSearchPopover, AdminQuarterlySalesReportsPage });
+ReactOnRails.register({ AdminNav, AdminSearchPopover, AdminSalesReportsPage });
 
 let clipboard: Clipboard | null = null;
 
---FILE---
@@ -34,67 +34,52 @@ const AdminSalesReportsPage = ({ title, countries, job_history, form_action, aut
   }, [countries]);
 
   return (
-    <div className="paragraphs">
-    <div className="card">
-      <div className="paragraphs">
-        <header>
-          <h2>{title}</h2>
-        </header>
+    <main>
+      <header>
+        <h1>{title}</h1>
+      </header>
 
-        <Form
-          url={form_action}
-          method="POST"
-          confirmMessage={false}
-          onSuccess={() => {
-            showAlert("Sales report job enqueued successfully!", "success");
-            window.location.reload();
-          }}
-        >
-          {(isLoading) => (
-            <section>
-              <header>Enqueue sales report jobs with custom date ranges</header>
+      <Form
+        url={form_action}
+        method="POST"
+        confirmMessage={false}
+        onSuccess={() => {
+          showAlert("Sales report job enqueued successfully!", "success");
+          window.location.reload();
+        }}
+      >
+        {(isLoading) => (
+          <section>
+            <header>
+              Enqueue sales report jobs with custom date ranges
+            </header>
 
-              <fieldset>
-                <legend>
-                  <label htmlFor="country_code">Country</label>
-                </legend>
-                <select name="sales_report[country_code]" id="country_code" required>
-                  <option value="">Select country</option>
-                  {countries.map(([name, code]) => (
-                    <option key={code} value={code}>
-                      {name}
-                    </option>
-                  ))}
-                </select>
-              </fieldset>
+            <label htmlFor="country_code">Country</label>
+            <select name="sales_report[country_code]" id="country_code" required>
+              <option value="">Select country</option>
+              {countries.map(([name, code]) => (
+                <option key={code} value={code}>
+                  {name}
+                </option>
+              ))}
+            </select>
 
-              <fieldset>
-                <legend>
-                  <label htmlFor="start_date">Start date</label>
-                </legend>
-                <input name="sales_report[start_date]" id="start_date" type="date" required />
-              </fieldset>
+            <label htmlFor="start_date">Start date</label>
+            <input name="sales_report[start_date]" id="start_date" type="date" required />
 
-              <fieldset>
-                <legend>
-                  <label htmlFor="end_date">End date</label>
-                </legend>
-                <input name="sales_report[end_date]" id="end_date" type="date" required />
-              </fieldset>
+            <label htmlFor="end_date">End date</label>
+            <input name="sales_report[end_date]" id="end_date" type="date" required />
 
-              <button type="submit" className="button primary" disabled={isLoading}>
-                {isLoading ? "Enqueueing..." : "Enqueue report job"}
-              </button>
+            <button type="submit" className="button primary" disabled={isLoading}>
+              {isLoading ? "Enqueueing..." : "Enqueue report job"}
+            </button>
 
-              <input type="hidden" name="authenticity_token" value={authenticity_token} />
-            </section>
-          )}
-        </Form>
-      </div>
-    </div>
+            <input type="hidden" name="authenticity_token" value={authenticity_token} />
+          </section>
+        )}
+      </Form>
 
-    <div className="card">
-      <div className="paragraphs">
+      <section>
         <header><h3>History</h3></header>
         {job_history.length > 0 ? (
           <table>
@@ -134,9 +119,8 @@ const AdminSalesReportsPage = ({ title, countries, job_history, form_action, aut
             <h2>No jobs enqueued yet.</h2>
           </div>
         )}
-      </div>
-    </div>
-  </div>
+      </section>
+    </main>
   );
 };
 
---FILE---
@@ -35,108 +35,110 @@ const AdminSalesReportsPage = ({ title, countries, job_history, form_action, aut
 
   return (
     <div className="paragraphs">
-    <div className="card">
-      <div className="paragraphs">
-        <header>
-          <h2>{title}</h2>
-        </header>
+      <div className="card">
+        <div className="paragraphs">
+          <header>
+            <h2>{title}</h2>
+          </header>
 
-        <Form
-          url={form_action}
-          method="POST"
-          confirmMessage={false}
-          onSuccess={() => {
-            showAlert("Sales report job enqueued successfully!", "success");
-            window.location.reload();
-          }}
-        >
-          {(isLoading) => (
-            <section>
-              <header>Enqueue sales report jobs with custom date ranges</header>
+          <Form
+            url={form_action}
+            method="POST"
+            confirmMessage={false}
+            onSuccess={() => {
+              showAlert("Sales report job enqueued successfully!", "success");
+              window.location.reload();
+            }}
+          >
+            {(isLoading) => (
+              <section>
+                <header>Enqueue sales report jobs with custom date ranges</header>
 
-              <fieldset>
-                <legend>
-                  <label htmlFor="country_code">Country</label>
-                </legend>
-                <select name="sales_report[country_code]" id="country_code" required>
-                  <option value="">Select country</option>
-                  {countries.map(([name, code]) => (
-                    <option key={code} value={code}>
-                      {name}
-                    </option>
-                  ))}
-                </select>
-              </fieldset>
+                <fieldset>
+                  <legend>
+                    <label htmlFor="country_code">Country</label>
+                  </legend>
+                  <select name="sales_report[country_code]" id="country_code" required>
+                    <option value="">Select country</option>
+                    {countries.map(([name, code]) => (
+                      <option key={code} value={code}>
+                        {name}
+                      </option>
+                    ))}
+                  </select>
+                </fieldset>
 
-              <fieldset>
-                <legend>
-                  <label htmlFor="start_date">Start date</label>
-                </legend>
-                <input name="sales_report[start_date]" id="start_date" type="date" required />
-              </fieldset>
+                <fieldset>
+                  <legend>
+                    <label htmlFor="start_date">Start date</label>
+                  </legend>
+                  <input name="sales_report[start_date]" id="start_date" type="date" required />
+                </fieldset>
 
-              <fieldset>
-                <legend>
-                  <label htmlFor="end_date">End date</label>
-                </legend>
-                <input name="sales_report[end_date]" id="end_date" type="date" required />
-              </fieldset>
+                <fieldset>
+                  <legend>
+                    <label htmlFor="end_date">End date</label>
+                  </legend>
+                  <input name="sales_report[end_date]" id="end_date" type="date" required />
+                </fieldset>
 
-              <button type="submit" className="button primary" disabled={isLoading}>
-                {isLoading ? "Enqueueing..." : "Enqueue report job"}
-              </button>
+                <button type="submit" className="button primary" disabled={isLoading}>
+                  {isLoading ? "Enqueueing..." : "Enqueue report job"}
+                </button>
 
-              <input type="hidden" name="authenticity_token" value={authenticity_token} />
-            </section>
-          )}
-        </Form>
+                <input type="hidden" name="authenticity_token" value={authenticity_token} />
+              </section>
+            )}
+          </Form>
+        </div>
       </div>
-    </div>
 
-    <div className="card">
-      <div className="paragraphs">
-        <header><h3>History</h3></header>
-        {job_history.length > 0 ? (
-          <table>
-            <thead>
-              <tr>
-                <th>Country</th>
-                <th>Date range</th>
-                <th>Enqueued at</th>
-                <th>Status</th>
-                <th>Download</th>
-              </tr>
-            </thead>
-            <tbody>
-              {job_history.map((job, index) => (
-                <tr key={index}>
-                  <td>{countryCodeToName[job.country_code] || job.country_code}</td>
-                  <td>
-                    {job.start_date} to {job.end_date}
-                  </td>
-                  <td>{new Date(job.enqueued_at).toLocaleString()}</td>
-                  <td>{job.status}</td>
-                  <td>
-                    {job.status === "completed" && job.download_url ? (
-                      <a href={job.download_url} className="button small" target="_blank" rel="noopener noreferrer">
-                        Download CSV
-                      </a>
-                    ) : (
-                      <span>-</span>
-                    )}
-                  </td>
+      <div className="card">
+        <div className="paragraphs">
+          <header>
+            <h3>History</h3>
+          </header>
+          {job_history.length > 0 ? (
+            <table>
+              <thead>
+                <tr>
+                  <th>Country</th>
+                  <th>Date range</th>
+                  <th>Enqueued at</th>
+                  <th>Status</th>
+                  <th>Download</th>
                 </tr>
-              ))}
-            </tbody>
-          </table>
-        ) : (
-          <div className="placeholder">
-            <h2>No jobs enqueued yet.</h2>
-          </div>
-        )}
+              </thead>
+              <tbody>
+                {job_history.map((job, index) => (
+                  <tr key={index}>
+                    <td>{countryCodeToName[job.country_code] || job.country_code}</td>
+                    <td>
+                      {job.start_date} to {job.end_date}
+                    </td>
+                    <td>{new Date(job.enqueued_at).toLocaleString()}</td>
+                    <td>{job.status}</td>
+                    <td>
+                      {job.status === "completed" && job.download_url ? (
+                        <a href={job.download_url} className="button small" target="_blank" rel="noopener noreferrer">
+                          Download CSV
+                        </a>
+                      ) : (
+                        <span>-</span>
+                      )}
+                    </td>
+                  </tr>
+                ))}
+              </tbody>
+            </table>
+          ) : (
+            <div className="placeholder">
+              <h2>No jobs enqueued yet.</h2>
+            </div>
+          )}
+        </div>
       </div>
     </div>
-  </div>
   );
 };
 
---FILE---
@@ -4,11 +4,11 @@ import ReactOnRails from "react-on-rails";
 import BasePage from "$app/utils/base_page";
 
 import AdminNav from "$app/components/server-components/Admin/Nav";
-import AdminQuarterlySalesReportsPage from "$app/components/server-components/Admin/QuarterlySalesReportsPage";
+import AdminSalesReportsPage from "$app/components/server-components/Admin/SalesReportsPage";
 import AdminSearchPopover from "$app/components/server-components/Admin/SearchPopover";
 
 BasePage.initialize();
-ReactOnRails.register({ AdminNav, AdminSearchPopover, AdminQuarterlySalesReportsPage });
+ReactOnRails.register({ AdminNav, AdminSearchPopover, AdminSalesReportsPage });
 
 let clipboard: Clipboard | null = null;
 
---FILE---
@@ -4,6 +4,7 @@ class Admin::SalesReportsController < Admin::BaseController
   before_action :set_react_component_props, only: [:index]
 
   def index
+    @title = "Sales reports"
   end
 
   def create
---FILE---
@@ -17,14 +17,13 @@ type JobHistoryItem = {
 };
 
 type Props = {
-  title: string;
   countries: [string, string][];
   job_history: JobHistoryItem[];
   form_action: string;
   authenticity_token: string;
 };
 
-const AdminSalesReportsPage = ({ title, countries, job_history, form_action, authenticity_token }: Props) => {
+const AdminSalesReportsPage = ({ countries, job_history, form_action, authenticity_token }: Props) => {
   const countryCodeToName = React.useMemo(() => {
     const map: Record<string, string> = {};
     countries.forEach(([name, code]) => {
@@ -35,10 +34,6 @@ const AdminSalesReportsPage = ({ title, countries, job_history, form_action, aut
 
   return (
     <main>
-      <header>
-        <h1>{title}</h1>
-      </header>
-
       <Form
         url={form_action}
         method="POST"
@@ -80,7 +75,6 @@ const AdminSalesReportsPage = ({ title, countries, job_history, form_action, aut
       </Form>
 
       <section>
-        <header><h3>History</h3></header>
         {job_history.length > 0 ? (
           <table>
             <thead>
---FILE---
@@ -66,7 +66,7 @@ const AdminSalesReportsPage = ({ countries, job_history, form_action, authentici
             <input name="sales_report[end_date]" id="end_date" type="date" required />
 
             <button type="submit" className="button primary" disabled={isLoading}>
-              {isLoading ? "Enqueueing..." : "Enqueue report job"}
+              {isLoading ? "Generating..." : "Generate report"}
             </button>
 
             <input type="hidden" name="authenticity_token" value={authenticity_token} />
---FILE---
@@ -84,7 +84,7 @@
       select "United Kingdom", from: "sales_report[country_code]"
       fill_in "sales_report[start_date]", with: "2023-01-01"
       fill_in "sales_report[end_date]", with: "2023-03-31"
-      click_button "Enqueue report job"
+      click_button "Generate report"
 
       expect(GenerateSalesReportJob).to have_enqueued_sidekiq_job(
         "GB",
@@ -102,7 +102,7 @@
       select "Australia", from: "sales_report[country_code]"
       fill_in "sales_report[start_date]", with: "2023-04-01"
       fill_in "sales_report[end_date]", with: "2023-06-30"
-      click_button "Enqueue report job"
+      click_button "Generate report"
 
       expect(GenerateSalesReportJob).to have_enqueued_sidekiq_job(
         "AU",

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** medium

**Notes (brief reason):** Spot-checks across controllers, jobs, Redis keys, UI, and specs show the new sales reports page, date-range handling, renames, and job history matching the described behavior despite the large diff.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** From routing through the renamed controller and jobs to the form and job-tracking persistence, the code implements the sales reports workflow outlined in the PR message.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Considering both perspectives, the implementation is judged to deliver the described sales reports feature with matching renames and job tracking, though it is large enough to merit medium overall confidence.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
