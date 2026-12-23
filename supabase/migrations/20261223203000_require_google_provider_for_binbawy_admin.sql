-- Require the authorised Google identity, not merely an email and role label,
-- for BINBAWY TECH UG administrator access. The role claim is server-managed
-- app_metadata; the providers claim confirms Google is linked to this identity.

CREATE OR REPLACE FUNCTION private.is_binbawy_google_admin()
RETURNS boolean
LANGUAGE sql
STABLE
SECURITY INVOKER
SET search_path = ''
AS $function$
  SELECT
    (auth.jwt() ->> 'email') = 'binbawy@gmail.com'
    AND (auth.jwt() -> 'app_metadata' ->> 'role') = 'admin'
    AND COALESCE((auth.jwt() -> 'app_metadata' -> 'providers') ? 'google', false);
$function$;

REVOKE ALL ON FUNCTION private.is_binbawy_google_admin() FROM PUBLIC, anon;
GRANT EXECUTE ON FUNCTION private.is_binbawy_google_admin() TO authenticated;

DROP POLICY IF EXISTS "admin manage build milestones" ON public.binbawy_build_milestones;
CREATE POLICY "admin manage build milestones" ON public.binbawy_build_milestones
  FOR ALL TO authenticated
  USING ((SELECT private.is_binbawy_google_admin()))
  WITH CHECK ((SELECT private.is_binbawy_google_admin()));

DROP POLICY IF EXISTS "client read own build milestones or admin" ON public.binbawy_build_milestones;
CREATE POLICY "client read own build milestones or admin" ON public.binbawy_build_milestones
  FOR SELECT TO authenticated
  USING (
    EXISTS (
      SELECT 1
      FROM public.binbawy_build_projects p
      WHERE p.id = binbawy_build_milestones.project_id
        AND (p.user_id = (SELECT auth.uid()) OR (SELECT private.is_binbawy_google_admin()))
    )
  );

DROP POLICY IF EXISTS "admin manage build projects" ON public.binbawy_build_projects;
CREATE POLICY "admin manage build projects" ON public.binbawy_build_projects
  FOR ALL TO authenticated
  USING ((SELECT private.is_binbawy_google_admin()))
  WITH CHECK ((SELECT private.is_binbawy_google_admin()));

DROP POLICY IF EXISTS "client read own build projects or admin" ON public.binbawy_build_projects;
CREATE POLICY "client read own build projects or admin" ON public.binbawy_build_projects
  FOR SELECT TO authenticated
  USING (user_id = (SELECT auth.uid()) OR (SELECT private.is_binbawy_google_admin()));

DROP POLICY IF EXISTS "admin manage build quotes" ON public.binbawy_build_quotes;
CREATE POLICY "admin manage build quotes" ON public.binbawy_build_quotes
  FOR ALL TO authenticated
  USING ((SELECT private.is_binbawy_google_admin()))
  WITH CHECK ((SELECT private.is_binbawy_google_admin()));

DROP POLICY IF EXISTS "client read own build quotes or admin" ON public.binbawy_build_quotes;
CREATE POLICY "client read own build quotes or admin" ON public.binbawy_build_quotes
  FOR SELECT TO authenticated
  USING (
    EXISTS (
      SELECT 1
      FROM public.binbawy_build_projects p
      WHERE p.id = binbawy_build_quotes.project_id
        AND (p.user_id = (SELECT auth.uid()) OR (SELECT private.is_binbawy_google_admin()))
    )
  );

DROP POLICY IF EXISTS "Agency admins can review contractor profiles" ON public.binbawy_contractor_profiles;
CREATE POLICY "Agency admins can review contractor profiles" ON public.binbawy_contractor_profiles
  FOR SELECT TO authenticated
  USING ((SELECT private.is_binbawy_google_admin()));

DROP POLICY IF EXISTS "Agency admins can update contractor review status" ON public.binbawy_contractor_profiles;
CREATE POLICY "Agency admins can update contractor review status" ON public.binbawy_contractor_profiles
  FOR UPDATE TO authenticated
  USING ((SELECT private.is_binbawy_google_admin()))
  WITH CHECK ((SELECT private.is_binbawy_google_admin()));

DROP POLICY IF EXISTS "admin update applications" ON public.binbawy_job_applications;
CREATE POLICY "admin update applications" ON public.binbawy_job_applications
  FOR UPDATE TO authenticated
  USING ((SELECT private.is_binbawy_google_admin()))
  WITH CHECK ((SELECT private.is_binbawy_google_admin()));

DROP POLICY IF EXISTS "applicants read own applications" ON public.binbawy_job_applications;
CREATE POLICY "applicants read own applications" ON public.binbawy_job_applications
  FOR SELECT TO authenticated
  USING (applicant_id = (SELECT auth.uid()) OR (SELECT private.is_binbawy_google_admin()));

DROP POLICY IF EXISTS "admin create binbawy jobs" ON public.binbawy_jobs;
CREATE POLICY "admin create binbawy jobs" ON public.binbawy_jobs
  FOR INSERT TO authenticated
  WITH CHECK ((SELECT private.is_binbawy_google_admin()));

DROP POLICY IF EXISTS "admin delete binbawy jobs" ON public.binbawy_jobs;
CREATE POLICY "admin delete binbawy jobs" ON public.binbawy_jobs
  FOR DELETE TO authenticated
  USING ((SELECT private.is_binbawy_google_admin()));

DROP POLICY IF EXISTS "admin update binbawy jobs" ON public.binbawy_jobs;
CREATE POLICY "admin update binbawy jobs" ON public.binbawy_jobs
  FOR UPDATE TO authenticated
  USING ((SELECT private.is_binbawy_google_admin()))
  WITH CHECK ((SELECT private.is_binbawy_google_admin()));

DROP POLICY IF EXISTS "read published jobs or admin" ON public.binbawy_jobs;
CREATE POLICY "read published jobs or admin" ON public.binbawy_jobs
  FOR SELECT TO authenticated
  USING (published = true OR (SELECT private.is_binbawy_google_admin()));

DROP POLICY IF EXISTS "admin read service enquiries" ON public.binbawy_service_enquiries;
CREATE POLICY "admin read service enquiries" ON public.binbawy_service_enquiries
  FOR SELECT TO authenticated
  USING ((SELECT private.is_binbawy_google_admin()));

DROP POLICY IF EXISTS "admin update service enquiries" ON public.binbawy_service_enquiries;
CREATE POLICY "admin update service enquiries" ON public.binbawy_service_enquiries
  FOR UPDATE TO authenticated
  USING ((SELECT private.is_binbawy_google_admin()))
  WITH CHECK ((SELECT private.is_binbawy_google_admin()));

DROP POLICY IF EXISTS "client read own service enquiries or admin" ON public.binbawy_service_enquiries;
CREATE POLICY "client read own service enquiries or admin" ON public.binbawy_service_enquiries
  FOR SELECT TO authenticated
  USING (user_id = (SELECT auth.uid()) OR (SELECT private.is_binbawy_google_admin()));
