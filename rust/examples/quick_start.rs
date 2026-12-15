use crawlora_psa::{
    Client, ModelPsaPriceGuideCategoriesResponseDoc, PsaPriceGuideCategoriesParams,
};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .psa
        .price_guide_categories(Default::default())
        .await?;
    let data: ModelPsaPriceGuideCategoriesResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
