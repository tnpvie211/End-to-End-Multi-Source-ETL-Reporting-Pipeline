from etl.common.es.es_api import ESApi
from etl.common.fix_data.claim_file_manager import ClaimFileManager
from etl.common.logstash.logstash_util import LogstashManager
from etl.common.testing.check_doanh_thu_2_ti import CheckDoanhThu
from etl.data_source.get_data import DataSource
from config.config import CONFIG, CURRENT_ENV
from datetime import datetime, timedelta

from etl.report.report_manager import ReportManager
from etl.staging.claim_helper.claim_merge_manager import ClaimMergeManager
from etl.staging.claim_helper.claim_snapshot_manager import ClaimSnapshotManager
from etl.staging.claim_helper.gcn_anh_gddk_manager import GcnAnhGDDKManager, gcn_api
from etl.staging.claim_helper.hsbt_anh_manager import HsbtAnhManager
from etl.staging.function_staging import function_staging
from etl.staging.policies_staging import policies_staging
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


from sqlalchemy import MetaData, Table, create_engine
from etl.common.sqlalchemy.sqlalchemy_util import get_engine_url, get_engine_url_with_schema
from etl.common.model.migration_policies import migration as migration_policies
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
from etl.staging.watermark_helper.image_claim_manager import ImageClaimManager


def run():
    print(CONFIG)
    # date = datetime.today() - timedelta(30)
    # Crawl data from es.
    # date = datetime.today()
    # DataSource().get_data(date)
    staging()


def migration():
    url = get_engine_url(CONFIG['db'], CURRENT_ENV)
    engine = create_engine(url)
    metadata = MetaData()

    migration_policies(engine, metadata)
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

def staging():
    url = get_engine_url(CONFIG['db'], CURRENT_ENV)
    engine = create_engine(url)
    metadata = MetaData()

    url_postgres = get_engine_url_with_schema(CONFIG['postgres'], CURRENT_ENV)
    engine_postgres = create_engine(url_postgres)

    # migration_policies(engine, metadata)
    # migration_distribution_partner(engine, metadata)
    # migration_policy_endorsements(engine, metadata)
    # migration_reporting(engine, metadata)
    # migration_gara_partner(engine, metadata)

    # policies_staging().load_all_data(metadata, engine)
    # distribution_partner_staging().load_all_data(metadata, engine)
    # policy_endorsements_staging().load_all_data(metadata, engine)
    # company_staging().load_all_data(metadata, engine)
    # policy_document2_staging().load_all_data(metadata, engine)
    # gara_partner_staging().load_all_data(metadata, engine)
    # users_staging().load_all_data(metadata, engine)

    # start_date = datetime(2022, 3, 9)  # tạo folder 03-03 => crawl from day  2.
    # end_date = datetime(2022, 3, 15)  # tạo folder 03-03 => crawl from day  2.
    #
    # policies_staging().load_all_data_with_range(metadata, engine, start_date, end_date)
    # distribution_partner_staging().load_all_data_with_range(metadata, engine, start_date, end_date)
    # policy_endorsements_staging().load_all_data_with_range(metadata, engine, start_date, end_date)
    # company_staging().load_all_data_with_range(metadata, engine, start_date, end_date)
    # policy_document2_staging().load_all_data_with_range(metadata, engine, start_date, end_date)
    # gara_partner_staging().load_all_data_with_range(metadata, engine, start_date, end_date)
    # users_staging().load_all_data_with_range(metadata, engine, start_date, end_date)

    # claim_his_staging().load_all_data(metadata, engine, CONFIG, CURRENT_ENV)
    # start_date = '2022-02-28'
    # start_date = '2022-03-09'
    # start_date = '2022-02-23'
    # start_date = '2022-03-13'

    # claim_his_staging().load_all_data_with_range(metadata, engine, CONFIG, CURRENT_ENV,start_date)

    # doanh_thu_his_staging().load_all_data_thread(metadata, engine)
    # doanh_thu_his_staging().load_all_data_thread_2(metadata, engine, 0)
    # doanh_thu_his_staging().load_all_data_thread_failed(metadata, engine)
    # doanh_thu_his_staging().load_all_data_thread_failed_step2(metadata, engine)

    # doanh_thu_his_staging().load_all_data_thread(metadata, engine)

    # doanh_thu_his_staging().load_all_data_by_id(metadata, engine)
    # doanh_thu_his_staging().load_data_by_specific_id(metadata, engine, '0000017d69d0ab70-d6a9bf98a46e0001')

    # claim_doanh_thu_his_staging().load_all_data(metadata, engine, None, None)
    # HsbtAnhManager().run_merge(metadata, engine)
    # GcnAnhGDDKManager().load_all_data_thread(engine, metadata,)
    # GcnAnhGDDKManager().remove_duplicate(engine, metadata)

    # GcnAnhGDDKManager().run_merge(metadata,engine)

    # ClaimSnapshotManager().load_all_source(engine_postgres, engine, metadata)
    # # ClaimSnapshotManager().load_source_with_range(engine_postgres, engine, metadata, '2022-02-21', is_truncate=True)
    # ClaimSnapshotManager().load_to_staging(engine, metadata)
    # ClaimSnapshotManager().merge_data(engine, metadata)


def staging_claim():
    url = get_engine_url(CONFIG['db'], CURRENT_ENV)
    engine = create_engine(url)
    metadata = MetaData()

    url_postgres = get_engine_url_with_schema(CONFIG['postgres'], CURRENT_ENV)
    engine_postgres = create_engine(url_postgres)
    # #1. load to staging claim
    claim_his_staging().load_all_data(metadata, engine, CONFIG, CURRENT_ENV)

    # #2. load claim_snapshot
    ClaimSnapshotManager().load_to_staging(engine, metadata)

    # 2.1 merge snapshot & staging
    ClaimMergeManager().merge_data(engine, metadata)

    # # #3. load photos from gddk
    GcnAnhGDDKManager().load_all_data_thread(engine, metadata)
    # 3.1 load photos from app
    # ExtractClaimHisFile().load_all_data_v2(engine, metadata)
    ExtractClaimHisFile().load_all_data_v3(engine, metadata)


    # # #4. merge app photos & gdkk photos
    ClaimMergeManager().merge_with_anh(engine, metadata)
    #
    # # #5. load claim_doanh_thu staging
    claim_doanh_thu_his_staging().load_all_data(metadata, engine, None, None)
    # # #6. load to dwh
    ClaimSnapshotManager().merge_data_v2(engine, metadata)


def staging_policies():
    url = get_engine_url(CONFIG['db'], CURRENT_ENV)
    engine = create_engine(url)
    metadata = MetaData()

    url_postgres = get_engine_url_with_schema(CONFIG['postgres'], CURRENT_ENV)
    engine_postgres = create_engine(url_postgres)
    # start_date = datetime(2022, 3, 9)  # tạo folder 03-03 => crawl from day  2.
    # end_date = datetime(2022, 3, 15)  # tạo folder 03-03 => crawl from day  2.
    # start_date = datetime(2022, 4, 1)  # tạo folder 03-03 => crawl from day  2.
    # end_date = datetime(2022, 4, 13)
    start_date = datetime(2022, 4, 29)  # tạo folder 03-03 => crawl from day  2.
    end_date = datetime.now()
    policies_staging().load_all_data_with_range(metadata, engine, start_date, end_date)
    # distribution_partner_staging().load_all_data_with_range(metadata, engine, start_date, end_date)
    # policy_endorsements_staging().load_all_data_with_range(metadata, engine, start_date, end_date)
    # company_staging().load_all_data_with_range(metadata, engine, start_date, end_date)
    # policy_document2_staging().load_all_data_with_range(metadata, engine, start_date, end_date)
    # gara_partner_staging().load_all_data_with_range(metadata, engine, start_date, end_date)
    # users_staging().load_all_data_with_range(metadata, engine, start_date, end_date)
    # function_staging().load_all_data_with_range(metadata, engine, start_date, end_date)

    # policies_staging().load_all_data(metadata, engine)
    # distribution_partner_staging().load_all_data(metadata, engine)
    # policy_endorsements_staging().load_all_data(metadata, engine)
    # company_staging().load_all_data(metadata, engine)
    # policy_document2_staging().load_all_data(metadata, engine)
    # gara_partner_staging().load_all_data(metadata, engine)
    # users_staging().load_all_data(metadata, engine)
    # function_staging().load_all_data(metadata, engine)
    # quotes_staging().load_all_data(metadata, engine)
    # department_staging().load_all_data(metadata, engine)


#load data from HRManager
def staging_hr():
    url = get_engine_url(CONFIG['db'], CURRENT_ENV)
    engine = create_engine(url)
    metadata = MetaData()

    HRManager().load_data(engine, metadata)

#check water mark, load watermark, merge_staging and merge claim file from ImageClaimManager
def staging_watermark():
    url = get_engine_url(CONFIG['db'], CURRENT_ENV)
    engine = create_engine(url)
    metadata = MetaData()
    ImageClaimManager().check_watermarks_with_thread(engine, metadata)
    ImageClaimManager().load_watermark_data(engine, metadata)
    ImageClaimManager().merge_staging(engine, metadata)
    ImageClaimManager().merge_claim_file(engine, metadata)

#Get data from ClaimSource, claim_his_staging, ClaimSnapshotManager, ImageClaimManager (mostly from Postgres)
def crawling_all_data():
    # url = get_engine_url(CONFIG['db'], CURRENT_ENV)
    # DataSource().get_min_updatedDate()
    # DataSource().get_data_first_time()
    # date = datetime(2022, 2, 6)
    # date = datetime(2022, 2, 6)
    # date = datetime(2022, 2, 23)
    #
    # print("date>>>", date,CURRENT_ENV)

    url = get_engine_url(CONFIG['db'], CURRENT_ENV)
    engine = create_engine(url)
    metadata = MetaData()

    url_postgres = get_engine_url_with_schema(CONFIG['postgres'], CURRENT_ENV)
    engine_postgres = create_engine(url_postgres)

    # 0. Crawl policy data.
    # start_date = datetime(2022, 3, 28)  # create folder 03-03 => crawl from day  2.
    # end_date = datetime(2022, 3, 29)  # create folder 03-03 => crawl from day  2.
    # start_date = datetime(2022, 3, 31)  # create folder 03-03 => crawl from day  2.
    # end_date = datetime(2022, 4, 13)  # create folder 03-03 => crawl from day  2.
    start_date = datetime(2022, 4, 12)  # create folder 03-03 => crawl from day  2.
    end_date = datetime(2022, 4, 27)  # create folder 03-03 => crawl from day  2.
    start_date = datetime(2022, 4, 12)  # create folder 03-03 => crawl from day  2.
    end_date = datetime(2022, 4, 27)  # create folder 03-03 => crawl from day  2.
    # DataSource().get_data_from(start_date, end_date)
    # DataSource().get_data_first_time()

    # 1. get claim + claim_file + masterdata
    ClaimSource().crawl_data(engine_postgres, engine, metadata)

    # 2. get claim_his của a Ngọc
    claim_his_staging().load_all_data(metadata, engine, CONFIG, CURRENT_ENV)
    # start_date = '2022-04-01'
    # claim_his_staging().load_all_data_with_range(metadata, engine, CONFIG, CURRENT_ENV,start_date)

    # start_date = '2022-02-21'
    # ClaimSnapshotManager().load_source_with_range(engine_postgres, engine, metadata, '2022-02-21', is_truncate=True)
    # 3. get snapshot
    ClaimSnapshotManager().load_all_source(engine_postgres, engine, metadata)
    # start_date = datetime(2022, 3, 24)
    start_date = '2022-03-31'
    end_date = '2022-04-13'

    # ClaimSnapshotManager().load_source_with_range(engine_postgres, engine, metadata, start_date, end_date, True)

    # 4. get doanh_thu

    # doanh_thu_his_staging().load_all_data_thread_2(metadata, engine, 0)
    # 4.0 get doanh thu trong khoảng thời gian
    start_date = '2022-03-31'
    # doanh_thu_his_staging().load_all_data_thread_with_date(metadata, engine, start_date)
    # 4.1 get doanh thu failed.
    # doanh_thu_his_staging().load_all_data_thread_failed(metadata, engine)

    # 4.2 get doanh thu failed step 2
    # doanh_thu_his_staging().load_all_data_thread_failed_step1(metadata, engine)
    # 4.3 get doanh thu failed step 2
    # doanh_thu_his_staging().load_all_data_thread_failed_step2(metadata, engine)
    # 4.2.1 test policy
    # policy_id = '0000017d6e9d3556-aaaa458010ab0001'
    # policy_id = '0000017e65f4c2d8-d673e11367250001'
    # doanh_thu_his_staging().load_data_by_specific_id(metadata, engine, policy_id)

    # 5.0 crawl from day shows on watermark from app.
    # claim_id = '3a018cf1-9bfd-9db4-a995-3b0ec42c6941'
    # ImageClaimManager().download_by_claim_id( engine, claim_id)
    ImageClaimManager().download_with_thread(engine, metadata)

    pass


def upload_to_es():
    # name = 'report_1x'
    name = 'report_question'

    # ESApi().delete_index(f"{CURRENT_ENV}_{name}", CONFIG['es']['target'])

    LogstashManager().gen_config_update_or_insert(name, "select * from questions")
    LogstashManager().upload_es(name)

#ReportManager.run()
def run_report():
    url = get_engine_url(CONFIG['db'], CURRENT_ENV)
    engine = create_engine(url)
    metadata = MetaData()
    # ReportManager().update_completed_hits_with_value(engine, False)

    url_postgres = get_engine_url_with_schema(CONFIG['postgres'], CURRENT_ENV)
    engine_postgres = create_engine(url_postgres)
    manager = ReportManager()
    manager.run(engine, metadata, engine_postgres)

    # manager.run_claim(engine, engine_postgres, metadata)

# CheckDoanhThu().compare_with_bl_result()
def run_test():
    url = get_engine_url(CONFIG['db'], CURRENT_ENV)
    engine = create_engine(url)
    metadata = MetaData()
    # path = r'E:\WORKING\BI\BaoLongReporting\etl\common\testing\data\fix_T3 - Copy.xlsx'
    path = r'E:\WORKING\BI\BaoLongReporting\etl\common\testing\data\final_fix_T3.xlsx'
    path1 = r'E:\WORKING\BI\BaoLongReporting\etl\common\testing\data\result_bl.xlsx'

    # CheckDoanhThu().run_v2(engine, path, 'filter_data')
    CheckDoanhThu().compare_with_bl_result(path1, 'Sheet1', path1, 'Sheet2')

# ClaimFileManager().download_images_with_path(path)
def run_fix_data():
    path = r'E:\WORKING\BI\BaoLongReporting\etl\common\fix_data\data\claim_image_id.json'
    # ClaimFileManager().download_images_with_path(path)
    url_postgres = get_engine_url_with_schema(CONFIG['postgres'], CURRENT_ENV)
    engine_postgres = create_engine(url_postgres)
    path = r'E:\WORKING\BI\BaoLongReporting\etl\common\fix_data\data\claim_image_id.json'
    ClaimFileManager().download_images_with_path(path)
    # path = r'E:\WORKING\BI\BaoLongReporting\etl\common\fix_data\data\claim_image_id.csv'
    # ClaimFileManager().download_images_with_csv_path(path)

    # claim_id = '3a025fe6-5508-18ba-bda5-64799b7989d3'
    # ClaimFileManager().fix_data(engine_postgres, claim_id)


if __name__ == '__main__':
    # run()
    # upload_to_es()
    migration()
    # crawling_all_data()
    # staging_claim()
    staging_policies()
    # staging_hr()
    # staging_watermark()
    # run_report()
    # staging()
    # run_test()
    # run_fix_data()

    #
    # a = range(10)
    # a = list(a)
    # print("a>>>",list(a))
    # x = a[0:1]
    # x1 = a[1:2]
    # x2 = a[2:4]
    # x2 = a[2:len(a)]
    # print('x>>>',len(x), print(list(x)))
    # print('x1>>>',len(x1), print(x1))
    # print('x1>>>',len(x2), print(x2))

    # rs = gcn_api().get_by_so_gcn('OT210145420', '0000017e6b334b32-d673e11367250001', [20220308,
    #         20220311,
    #         20220312])
    # print(rs)
