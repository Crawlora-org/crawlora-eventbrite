use crawlora_eventbrite::{Client, EventbriteLocationsParams, ModelEventbriteLocationsResponseDoc};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .eventbrite
        .locations(EventbriteLocationsParams {
            q: Some("New York".to_owned()),
            ..Default::default()
        })
        .await?;
    let data: ModelEventbriteLocationsResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
