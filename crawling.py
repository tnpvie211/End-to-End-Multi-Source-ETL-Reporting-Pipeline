from common.date_util import DateFormat
from etl.common.audit.audit_manager import AuditManager, AuditSpecialName
from etl.common.es.es_api import ESApi
from etl.common.fix_data.claim_file_manager import ClaimFileManager
from etl.common.logstash.logstash_util import LogstashManager
from etl.common.testing.check_doanh_thu_2_ti import CheckDoanhThu
from etl.common.testing.check_pasc import CheckPasc
from etl.common.testing.check_thieu_bt02_2055 import CheckHsbt
from etl.data_source.get_data import DataSource
from config.config import CONFIG, CURRENT_ENV
from datetime import datetime, timedelta

from etl.data_source.mongo_source import MongoDataSource
from etl.report.report_doanh_thu_his import ReportDoanhThuHis
from etl.report.report_doanh_thu_his_test import ReportDoanhThuHisTest
from etl.report.report_hr_agency import ReportHRAgency
from etl.report.report_hr_agency_doanhthu import ReportHRAgencyRevenue
from etl.report.report_hr_agency_phanbo import ReportHRAgencyAllocation
from etl.report.report_hsbt import ReportHSBT
from etl.report.report_manager import ReportManager
from etl.staging.claim_helper.claim_merge_manager import ClaimMergeManager
from etl.staging.claim_helper.claim_snapshot_manager import ClaimSnapshotManager
from etl.staging.claim_helper.gcn_anh_gddk_manager import GcnAnhGDDKManager, gcn_api
from etl.staging.claim_helper.hsbt_anh_manager import HsbtAnhManager
from etl.staging.claim_helper.pasc_manager import PASCManager
from etl.staging.damage_task_staging import damage_task_staging
from etl.staging.function_staging import function_staging
# from etl.staging.policies_staging import policies_staging
from etl.staging.distribution_partner_staging import distribution_partner_staging
from etl.staging.policy_endorsements_staging import policy_endorsements_staging
from etl.staging.company_staging import company_staging
from etl.staging.policy_document2_staging import policy_document2_staging
from etl.staging.gara_partner_staging import gara_partner_staging
from etl.staging.user_helper.hr_manager import HRManager
from etl.staging.users_staging import users_staging
from etl.staging.claim_his_staging import claim_his_staging, ClaimSource, ExtractClaimHisBt01, ExtractClaimHisFile
from etl.staging.doanh_thu_his_staging import doanh_thu_his_staging
from etl.staging.claim_doanh_thu_his_staging import claim_doanh_thu_his_staging
from etl.staging.quotes_staging import quotes_staging
from etl.staging.department_staging import department_staging
from etl.staging.customer_requirement_staging import customer_requirement_staging
from etl.staging.customers_staging import customers_staging
from etl.staging.task_index_staging import task_index_staging
from etl.staging.secondary_role_staging import secondary_role_staging
from etl.staging.task_document_staging import task_document_staging
from etl.staging.policies_mongo_staging import policies_mongo_staging
from etl.staging.insured_object_mongo_staging import insured_object_mongo_staging
from etl.staging.agency_staging import agency_staging
from etl.staging.allocation_staging import allocation_staging

from sqlalchemy import MetaData, Table, create_engine
from etl.common.sqlalchemy.sqlalchemy_util import get_engine_url, get_engine_url_with_schema
# from etl.common.model.migration_policies import migration as migration_policies
from etl.common.model.migration_distribution_partner import migration as migration_distribution_partner
from etl.common.model.migration_policy_endorsements import migration as migration_policy_endorsements
from etl.common.model.migration_reporting import migration as migration_reporting
from etl.common.model.migration_company import migration as migration_company
from etl.common.model.migration_policy_document2 import migration as migration_policy_document2
from etl.common.model.migration_gara_partner import migration as migration_gara_partner
from etl.common.model.migration_users import migration as migration_users
from etl.common.model.migration_claim_his import migration as migration_claim_his
from etl.common.model.migration_doanh_thu_his import migration as migration_doanh_thu_his
from etl.common.model.migration_claim_doanh_thu_his import migration as migration_claim_doanh_thu_his
from etl.common.model.migration_function import migration as migration_function
from etl.common.model.migration_quotes import migration as migration_quotes
from etl.common.model.migration_user_his import migration as migration_user_his
from etl.common.model.migration_department import migration as migration_department
from etl.common.model.migration_customer_requirement import migration as migration_customer_requirement
from etl.common.model.migration_customers import migration as migration_customers
from etl.common.model.migration_task_index import migration as migration_task_index
from etl.common.model.migration_secondary_role import migration as migration_secondary_role
from etl.common.model.migration_task_document import migration as migration_task_document
from etl.common.model.migration_damage_task import migration as migration_damage_task
from etl.common.model.migration_policies_mongo import migration as migration_policies_mongo
from etl.common.model.migration_agency import migration as migration_agency
from etl.common.model.migration_allocation import migration as migration_allocation
from etl.common.model.migration_audit import migration as migration_audit
from etl.common.model.migration_pasc_his import migration as migration_pasc_his

from etl.staging.watermark_helper.image_claim_manager import ImageClaimManager


class Crawling:
    def __init__(self):
        super().__init__()
        self.audit_manager = AuditManager()

    def migration(self):
        url = get_engine_url(CONFIG['db'], CURRENT_ENV)
        engine = create_engine(url)
        metadata = MetaData()

        # migration_policies(engine, metadata)
        migration_distribution_partner(engine, metadata)
        migration_policy_endorsements(engine, metadata)
        migration_reporting(engine, metadata)
        migration_company(engine, metadata)
        migration_policy_document2(engine, metadata)
        migration_gara_partner(engine, metadata)
        migration_users(engine, metadata)
        migration_claim_his(engine, metadata)
        migration_doanh_thu_his(engine, metadata)
        migration_claim_doanh_thu_his(engine, metadata)
        migration_function(engine, metadata)
        migration_quotes(engine, metadata)
        migration_user_his(engine, metadata)
        migration_department(engine, metadata)
        migration_customer_requirement(engine, metadata)
        migration_customers(engine, metadata)
        migration_task_index(engine, metadata)
        migration_secondary_role(engine, metadata)
        migration_task_document(engine, metadata)
        migration_damage_task(engine, metadata)
        migration_policies_mongo(engine, metadata)
        migration_agency(engine, metadata)
        migration_allocation(engine, metadata)
        migration_audit(engine, metadata)
        migration_pasc_his(engine, metadata)

    def staging_claim(self):
        url = get_engine_url(CONFIG['db'], CURRENT_ENV)
        engine = create_engine(url)
        metadata = MetaData()

        # url_postgres = get_engine_url_with_schema(CONFIG['postgres'], CURRENT_ENV)
        # engine_postgres = create_engine(url_postgres)
        # #1. load to staging claim
        # claim_his_staging().load_all_data(metadata, engine, CONFIG, CURRENT_ENV)

        # # #2. load claim_snapshot
        ClaimSnapshotManager().load_to_staging(engine, metadata)
        #
        # # 2.1 merge snapshot và staging
        ClaimMergeManager().merge_data(engine, metadata)

        # # #3. load  anh gddk
        GcnAnhGDDKManager().load_all_data_thread(engine, metadata)
        GcnAnhGDDKManager().load_failed_thread(engine, metadata)

        # 3.1 load ảnh app
        # ExtractClaimHisFile().load_all_data_v2(engine, metadata)
        ExtractClaimHisFile().load_all_data_v3(engine, metadata)

        # # #4. merge anh app & anh gdkk
        ClaimMergeManager().merge_with_anh(engine, metadata)

        # # #5. load claim_doanh_thu staging
        claim_doanh_thu_his_staging().load_all_data(metadata, engine, None, None)
        # # #6. load to dwh
        ClaimSnapshotManager().merge_data_v2(engine, metadata)

    def staging_hr(self):
        url = get_engine_url(CONFIG['db'], CURRENT_ENV)
        engine = create_engine(url)
        metadata = MetaData()

        HRManager().load_data(engine, metadata)

    def staging_watermark(self):
        url = get_engine_url(CONFIG['db'], CURRENT_ENV)
        engine = create_engine(url)
        metadata = MetaData()
        # ImageClaimManager().check_watermarks_with_thread(engine, metadata)
        # ImageClaimManager().load_watermark_data(engine, metadata)
        ImageClaimManager().merge_staging(engine, metadata)
        ImageClaimManager().merge_claim_file(engine, metadata)

    def staging_pasc(self):
        url = get_engine_url(CONFIG['db'], CURRENT_ENV)
        engine = create_engine(url)
        metadata = MetaData()
        self.audit_manager.wrapper(engine, metadata,AuditSpecialName.staging_pasc_snapshot,f'',
                                   callback=lambda:  ClaimSnapshotManager().load_to_staging_pasc(engine, metadata))

        self.audit_manager.wrapper(engine, metadata, AuditSpecialName.dwh_pasc_snapshot, f'',
                                   callback=lambda: PASCManager().run(engine, metadata))

    def staging(self):
        self.staging_watermark()
        self.staging_claim()
        self.staging_hr()
        self.staging_pasc()

    def load_es(self, metadata, engine, start_date: datetime, end_date):
        # 1.0 cào es index source
        # DataSource().get_data_first_time()
        # DataSource().get_data_first_time_v2()

        # # 1.1 load es index vào mysql
        # start_date = datetime(2022, 5, 31)
        # end_date = datetime(2022, 6, 16)
        self.audit_manager.wrapper(engine, metadata, AuditSpecialName.ES, f'{start_date}->{end_date}',
                                   callback=lambda: DataSource().get_data_from(start_date, end_date))
        distribution_partner_staging().load_all_data_with_range(metadata, engine, start_date, end_date)
        policy_endorsements_staging().load_all_data_with_range(metadata, engine, start_date, end_date)
        company_staging().load_all_data_with_range(metadata, engine, start_date, end_date)
        policy_document2_staging().load_all_data_with_range(metadata, engine, start_date, end_date)
        gara_partner_staging().load_all_data_with_range(metadata, engine, start_date, end_date)
        users_staging().load_all_data_with_range(metadata, engine, start_date, end_date)
        function_staging().load_all_data_with_range(metadata, engine, start_date, end_date)
        quotes_staging().load_all_data_with_range(metadata, engine, start_date, end_date)
        department_staging().load_all_data_with_range(metadata, engine, start_date, end_date)
        customer_requirement_staging().load_all_data_with_range(metadata, engine, start_date, end_date)
        customers_staging().load_all_data_with_range(metadata, engine, start_date, end_date)
        task_index_staging().load_all_data_with_range(metadata, engine, start_date, end_date)
        secondary_role_staging().load_all_data_with_range(metadata, engine, start_date, end_date)
        task_document_staging().load_all_data_with_range(metadata, engine, start_date, end_date)
        allocation_staging().load_all_data_with_range(metadata, engine, start_date, end_date)
        agency_staging().load_all_data_with_range(metadata, engine, start_date, end_date)

    def staging_policy(self, engine, metadata, start_date, end_date):
        pk_doanh_thu = self.audit_manager.start(engine, metadata, AuditSpecialName.source_doanh_thu_his)

        doanh_thu_his_staging().load_all_data_thread_with_date(metadata, engine,
                                                               start_date.strftime(DateFormat.DATE_NORMAL))
        # # # # # 4.1 lấy doanh thu failed.
        doanh_thu_his_staging().load_all_data_thread_failed(metadata, engine)
        # # #
        # # # # 4.2 lấy doanh thu failed step 2
        doanh_thu_his_staging().load_all_data_thread_failed_step1(metadata, engine)
        # # # 4.3 lấy doanh thu failed step 2
        doanh_thu_his_staging().load_all_data_thread_failed_step2(metadata, engine)

        self.audit_manager.stop(engine, metadata, pk_doanh_thu)
        # 4.2.1 test policy
        # policy_id = '0000017d6e9d3556-aaaa458010ab0001'
        # policy_id = '0000017e65f4c2d8-d673e11367250001'
        # policy_id = '000001813d92c931-766a32a69855001d'

        # doanh_thu_his_staging().load_data_by_specific_id(metadata, engine, policy_id)
        # doanh_thu_his_staging().load_data_by_specific_id_v2(metadata, engine, [policy_id])

        # 5. Load báo cáo doanh thu
        self.audit_manager.wrapper(engine, metadata, AuditSpecialName.report_doanh_thu_his, f'{start_date}->{end_date}',
                                   callback=lambda: ReportDoanhThuHis().run_thread_with_page(engine, metadata, CONFIG, CURRENT_ENV))
        # ReportDoanhThuHis().run_thread_with_page(engine, metadata, CONFIG, CURRENT_ENV)
        # ReportDoanhThuHis().run(engine, metadata)

    def load_mongo(self, metadata, engine, start_date: datetime, end_date):
        self.audit_manager.wrapper(engine, metadata, AuditSpecialName.Mongo, f'{start_date}->{end_date}',
                                   callback=lambda: MongoDataSource().get_data_from(start_date, end_date))

        # policies_mongo_staging().load_all_data(metadata, engine)
        # insured_object_mongo_staging().load_all_data(metadata, engine)
        #
        self.audit_manager.wrapper(engine, metadata, AuditSpecialName.policies_mongo_staging,
                                   f'{start_date}->{end_date}',
                                   callback=lambda: policies_mongo_staging().load_all_data_with_range(metadata, engine,
                                                                                                      start_date,
                                                                                                      end_date))
        self.audit_manager.wrapper(engine, metadata, AuditSpecialName.insured_object_mongo_staging,
                                   f'{start_date}->{end_date}',
                                   callback=lambda: insured_object_mongo_staging().load_all_data_with_range(metadata,
                                                                                                            engine,
                                                                                                            start_date,
                                                                                                            end_date))

        # policies_mongo_staging().load_all_data_with_range(metadata, engine, start_date, end_date)
        # insured_object_mongo_staging().load_all_data_with_range(metadata, engine, start_date, end_date)
        # MongoDataSource().get_es_index_first_time('core_policies', False)
        # MongoDataSource().get_es_index_with_range_date('core_policies', False)

    def load_postgres(self, metadata, engine, engine_postgres):
        # 1. lấy claim + claim_file + masterdata
        # self.audit_manager.wrapper(engine, metadata, AuditSpecialName.source_claim,
        #                            callback=lambda: ClaimSource().crawl_data(engine_postgres, engine, metadata))
        #
        # # 2. lấy claim_his của a Ngọc
        # self.audit_manager.wrapper(engine, metadata, AuditSpecialName.source_claim_his,
        #                            callback=lambda: claim_his_staging().load_all_data(metadata, engine, CONFIG,
        #                                                                               CURRENT_ENV))

        # 3. lấy snapshot
        self.audit_manager.wrapper(engine, metadata, AuditSpecialName.source_claim_snapshot,
                                   callback=lambda: ClaimSnapshotManager().load_all_source(engine_postgres, engine,
                                                                                           metadata))

        # 4.0 Cào ảnh để check chụp từ app dựa trên watermark.
        # claim_id = '3a018cf1-9bfd-9db4-a995-3b0ec42c6941'
        # ImageClaimManager().download_by_claim_id( engine, claim_id)
        # ImageClaimManager().download_with_thread(engine, metadata)

        # 5.0 lấy damage_task
        self.audit_manager.wrapper(engine, metadata, AuditSpecialName.damage_task,
                                   callback=lambda: damage_task_staging().crawl_data(metadata, engine_postgres, engine))
        pass

    def crawling_data(self):
        url = get_engine_url(CONFIG['db'], CURRENT_ENV)
        engine = create_engine(url)
        metadata = MetaData()

        start_date = datetime(2021, 12, 23)  # tạo folder 03-03 => cào từ ngày 2.
        end_date = datetime(2021, 12, 24)  # tạo folder 03-03 => cào từ ngày 2.
        start_date = datetime(2022, 6, 21)  # tạo folder 03-03 => cào từ ngày 2.
        end_date = datetime(2022, 6, 22)  # tạo folder 03-03 => cào từ ngày 2.
        start_date = datetime(2022, 6, 22)  # tạo folder 03-03 => cào từ ngày 2.
        end_date = datetime(2022, 6, 24)  # tạo folder 03-03 => cào từ ngày 2.
        start_date = datetime(2022, 6, 16)  # tạo folder 03-03 => cào từ ngày 2.
        end_date = datetime(2022, 6, 26)  # tạo folder 03-03 => cào từ ngày 2.
        start_date = datetime(2022, 6, 30)  # tạo folder 03-03 => cào từ ngày 2.
        end_date = datetime(2022, 7, 2)  # tạo folder 03-03 => cào từ ngày 2.
        start_date = datetime(2022, 7, 1)  # tạo folder 03-03 => cào từ ngày 2.
        end_date = datetime(2022, 7, 7)  # tạo folder 03-03 => cào từ ngày 2.

        start_date = datetime(2022, 7, 6)  # tạo folder 03-03 => cào từ ngày 2.
        end_date = datetime(2022, 7, 23)  # tạo folder 03-03 => cào từ ngày 2.
        start_date = datetime(2022, 7, 22)  # tạo folder 03-03 => cào từ ngày 2.
        end_date = datetime(2022, 7, 30)  # tạo folder 03-03 => cào từ ngày 2.

        start_date = datetime(2022, 7, 29)  # tạo folder 03-03 => cào từ ngày 2.
        end_date = datetime(2022, 8, 4)  # tạo folder 03-03 => cào từ ngày 2.
        start_date = datetime(2022, 8, 3)  # tạo folder 03-03 => cào từ ngày 2.
        end_date = datetime(2022, 8, 13)  # tạo folder 03-03 => cào từ ngày 2.
        start_date = datetime(2022, 8, 12)  # tạo folder 03-03 => cào từ ngày 2.
        end_date = datetime(2022, 8, 20)  # tạo folder 03-03 => cào từ ngày 2.
        start_date = datetime(2022, 8, 19)  # tạo folder 03-03 => cào từ ngày 2.
        end_date = datetime(2022, 8, 29)  # tạo folder 03-03 => cào từ ngày 2.
        start_date = datetime(2022, 8, 28)  # tạo folder 03-03 => cào từ ngày 2.
        end_date = datetime(2022, 9, 5)  # tạo folder 03-03 => cào từ ngày 2.
        start_date = datetime(2022, 9, 4)  # tạo folder 03-03 => cào từ ngày 2.
        end_date = datetime(2022, 9, 11)  # tạo folder 03-03 => cào từ ngày 2.
        start_date = datetime(2022, 9, 10)  # tạo folder 03-03 => cào từ ngày 2.
        end_date = datetime(2022, 9, 18)  # tạo folder 03-03 => cào từ ngày 2.
        start_date = datetime(2022, 9, 17)  # tạo folder 03-03 => cào từ ngày 2.
        end_date = datetime(2022, 9, 25)  # tạo folder 03-03 => cào từ ngày 2.
        start_date = datetime(2022, 9, 24)  # tạo folder 03-03 => cào từ ngày 2.
        end_date = datetime(2022, 10, 1)  # tạo folder 03-03 => cào từ ngày 2.
        start_date = datetime(2022, 9, 30)  # tạo folder 03-03 => cào từ ngày 2.
        end_date = datetime(2022, 10, 8)  # tạo folder 03-03 => cào từ ngày 2.

        self.load_es(metadata, engine, start_date, end_date)
        # self.load_mongo(metadata, engine, start_date, end_date)
        # self.staging_policy(engine, metadata, start_date, end_date)
        #
        url_postgres = get_engine_url_with_schema(CONFIG['postgres'], CURRENT_ENV)
        engine_postgres = create_engine(url_postgres)

        self.load_postgres(metadata, engine, engine_postgres)
        # start_date = datetime(2021, 12, 23)  # tạo folder 03-03 => cào từ ngày 2.
        # end_date = datetime(2021, 12, 24)  # tạo folder 03-03 => cào từ ngày 2.
        # start_date = datetime(2022, 6, 15)  # tạo folder 03-03 => cào từ ngày 2.
        # end_date = datetime(2022, 6, 16)  # tạo folder 03-03 => cào từ ngày 2.

    def craw_specific_policy_id(self):
        url = get_engine_url(CONFIG['db'], CURRENT_ENV)
        engine = create_engine(url)
        metadata = MetaData()

        url_postgres = get_engine_url_with_schema(CONFIG['postgres_asset'], CURRENT_ENV)
        engine_asset = create_engine(url_postgres)

        policy_id = '0000017f44b0cdb9-fe029154fbb80001'
        doanh_thu_his_staging().load_data_by_specific_id(metadata, engine, policy_id, engine_asset)
        ReportDoanhThuHis().run_thread_with_policies(engine, metadata, [policy_id])

    def run_report(self):
        url = get_engine_url(CONFIG['db'], CURRENT_ENV)
        engine = create_engine(url)
        metadata = MetaData()
        # ReportManager().update_completed_hits_with_value(engine, False)

        url_postgres = get_engine_url_with_schema(CONFIG['postgres'], CURRENT_ENV)
        engine_postgres = create_engine(url_postgres)

        # url_postgres = get_engine_url_with_schema(CONFIG['postgres_asset'], CURRENT_ENV)
        # engine_asset = create_engine(url_postgres)

        manager = ReportManager()
        manager.run_claim(engine, engine_postgres, metadata)

        engine_postgres = create_engine(url_postgres)
        manager.run(engine, metadata, engine_postgres)

        #
        # ReportDoanhThuHis().run_thread_with_page(engine, metadata, CONFIG, CURRENT_ENV)

        # ReportDoanhThuHis().run_thread_failed(engine_local, metadata, 221)
        # policy_id = '0000017e65f4c2d8-d673e11367250001'
        # ReportDoanhThuHis().run_thread_with_policies(engine, metadata, [policy_id])

        # start_date = '2022-05-01'
        # end_date = '2022-06-01'
        # # end_date = '2022-05-02'
        #
        # ReportHSBT().run(engine, metadata, start_date, end_date)
        # ReportHSBT().run(engine, metadata, '2022-05-01', '2022-06-01')
        #
        ReportHRAgency().run(engine, metadata)
        ReportHRAgencyAllocation().run(engine, metadata)
        # ReportHRAgencyRevenue().run(engine, metadata)
        # #
        # #
        # ReportDoanhThuHis().run(engine, metadata)

    def check(self):
        url = get_engine_url(CONFIG['db'], CURRENT_ENV)
        engine = create_engine(url)
        metadata = MetaData()
        # self.run_policy(engine, policy_id)
        # policy_id = '0000017e0fa06722-0ad5f26bd0010001'
        # ReportDoanhThuHisTest().run_thread_with_policies(engine, metadata, [policy_id])
        CheckHsbt().check(engine)

    def check_doanh_thu_theo_ky(self):
        url = get_engine_url(CONFIG['db'], CURRENT_ENV)
        engine = create_engine(url)
        metadata = MetaData()
        policy_id = '0000017e0fa06722-0ad5f26bd0010001'
        # ReportDoanhThuHisTest().run_thread_with_policies(engine, metadata, [policy_id])
        # ReportDoanhThuHisTest().run_thread_with_page(engine, metadata)
        ReportDoanhThuHisTest().run_thread_with_page(engine, metadata, CONFIG, CURRENT_ENV)

    def check_audit(self):
        url = get_engine_url(CONFIG['db'], CURRENT_ENV)
        engine = create_engine(url)
        metadata = MetaData()
        # pk = AuditManager().start(engine, metadata, AuditSpecialName.source_doanh_thu_his)
        # AuditManager().update(engine, metadata, pk)
        self.audit_manager.wrapper(engine, metadata, AuditSpecialName.source_doanh_thu_his,
                                   callback=lambda: print('ok'))

    def check_pasc(self):
        url = get_engine_url(CONFIG['db'], CURRENT_ENV)
        engine = create_engine(url)
        metadata = MetaData()
        CheckPasc().check_cost_dead(engine, metadata)

    def sync_audit(self):
        url = get_engine_url(CONFIG['db'], CURRENT_ENV)
        engine = create_engine(url)
        metadata = MetaData()
        self.audit_manager.sync(engine, metadata)

    def run_report_hsbt(self):
        url = get_engine_url(CONFIG['db'], CURRENT_ENV)
        engine = create_engine(url)
        metadata = MetaData()

        url_postgres = get_engine_url_with_schema(CONFIG['postgres'], CURRENT_ENV)
        engine_postgres = create_engine(url_postgres)
        # 2. lấy source_claim_snapshot
        # ClaimSource().crawl_data(engine_postgres, engine, metadata)
        # 3. lấy snapshot
        # ClaimSnapshotManager().load_all_source(engine_postgres, engine, metadata)
        # ReportHSBT().run(engine, metadata, '2022-01-01', '2022-08-09')
        # ReportHSBT().run(engine, metadata, '2022-07-01', '2022-08-01')
        ReportHSBT().run(engine, metadata, '2022-01-01', '2022-10-01')
        ReportHSBT().run(engine, metadata, '2022-09-01', '2022-10-01')

    def run(self):
        self.migration()
        # self.check()
        # self.check_audit()
        # self.check_doanh_thu_theo_ky()
        # self.check_pasc()
        # self.crawling_data()
        # self.staging()
        self.run_report()
        # self.run_report_hsbt()
        # self.sync_audit()



if __name__ == '__main__':
    Crawling().run()
