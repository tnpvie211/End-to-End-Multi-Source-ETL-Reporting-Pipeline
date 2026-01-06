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

def staging_claim():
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
    #
    # # # #3. load  anh gddk
    GcnAnhGDDKManager().load_all_data_thread(engine, metadata)
    GcnAnhGDDKManager().load_failed_thread(engine, metadata)
    #
    # # # 3.1 load ảnh app
    # # ExtractClaimHisFile().load_all_data_v2(engine, metadata)
    ExtractClaimHisFile().load_all_data_v3(engine, metadata)
    # #
    # # # # #4. merge anh app & anh gdkk
    ClaimMergeManager().merge_with_anh(engine, metadata)
    # # #
    # # # # #5. load claim_doanh_thu staging
    claim_doanh_thu_his_staging().load_all_data(metadata, engine, None, None)
    # # # #6. load to dwh
    ClaimSnapshotManager().merge_data_v2(engine, metadata)


def staging_hr():
    url = get_engine_url(CONFIG['db'], CURRENT_ENV)
    engine = create_engine(url)
    metadata = MetaData()

    HRManager().load_data(engine, metadata)

def staging_watermark():
    url = get_engine_url(CONFIG['db'], CURRENT_ENV)
    engine = create_engine(url)
    metadata = MetaData()
    # ImageClaimManager().check_watermarks_with_thread(engine, metadata)
    # ImageClaimManager().load_watermark_data(engine, metadata)
    ImageClaimManager().merge_staging(engine, metadata)
    ImageClaimManager().merge_claim_file(engine, metadata)

def run():
    migration()
    staging_watermark()
    staging_claim()
    staging_hr()

if __name__ == '__main__':
    run()
