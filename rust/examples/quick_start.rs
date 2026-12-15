use crawlora_sec::{Client, ModelSecCompanySearchResponseDoc, SecCompanySearchParams};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .sec
        .company_search(SecCompanySearchParams {
            q: Some("Apple".to_owned()),
            limit: Some(3),
            ..Default::default()
        })
        .await?;
    let data: ModelSecCompanySearchResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
